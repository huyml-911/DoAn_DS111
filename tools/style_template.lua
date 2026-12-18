-- Lọc pandoc: gán style của template DS111 (BT, - G1, + G2, TLTK) cho đoạn văn và gạch đầu dòng.
local trong_tltk = false
local function bt(blocks, ten)
  return pandoc.Div(blocks, {['custom-style'] = ten})
end
local function list_items(items, ten_cap1, ten_cap2, so_thu_tu)
  local out = {}
  for i, item in ipairs(items) do
    for _, b in ipairs(item) do
      if b.t == 'Para' or b.t == 'Plain' then
        local noi = b.content
        if so_thu_tu then table.insert(noi, 1, pandoc.Str(i .. '. ')) end
        table.insert(out, bt({pandoc.Para(noi)}, ten_cap1))
      elseif b.t == 'BulletList' or b.t == 'OrderedList' then
        for _, x in ipairs(list_items(b.content, ten_cap2, ten_cap2, b.t == 'OrderedList')) do table.insert(out, x) end
      else
        table.insert(out, b)
      end
    end
  end
  return out
end
function Pandoc(doc)
  local out = {}
  -- -M tltk=true: cả file là danh sách tài liệu tham khảo (dùng khi ghép vào template)
  if doc.meta.tltk then trong_tltk = true end
  for _, b in ipairs(doc.blocks) do
    if b.t == 'Header' then
      trong_tltk = (b.level == 1 and pandoc.utils.stringify(b):find('THAM KHẢO') ~= nil)
      table.insert(out, b)
    elseif b.t == 'Para' and #b.content == 1 and b.content[1].t == 'Image' then
      table.insert(out, b)
    elseif b.t == 'Para' or b.t == 'Plain' then
      local noi = b.content
      if trong_tltk and #noi > 0 and noi[1].t == 'Str' and noi[1].text:match('^%[%d+%]$') then
        -- style TLTK tự đánh số [n]: bỏ số gõ tay và khoảng trắng sau nó
        table.remove(noi, 1); if #noi > 0 and noi[1].t == 'Space' then table.remove(noi, 1) end
      end
      table.insert(out, bt({pandoc.Para(noi)}, trong_tltk and 'TLTK' or 'BT'))
    elseif b.t == 'Table' then
      -- chữ trong bảng: style BT của template (cỡ chữ, khoảng cách chỉnh trực tiếp ở bước Word)
      table.insert(out, pandoc.walk_block(b, {Plain = function(x) return pandoc.Div({pandoc.Para(x.content)}, {['custom-style'] = 'BT'}) end}))
    elseif b.t == 'BulletList' then
      for _, x in ipairs(list_items(b.content, '- G1', '+ G2', false)) do table.insert(out, x) end
    elseif b.t == 'OrderedList' then
      for _, x in ipairs(list_items(b.content, 'BT', '+ G2', true)) do table.insert(out, x) end
    else
      table.insert(out, b)
    end
  end
  return pandoc.Pandoc(out, doc.meta)
end
