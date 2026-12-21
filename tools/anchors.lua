-- 把译文中的 <a id="..."></a> 原始 HTML 锚点转成 LaTeX \hypertarget，
-- 使合并成单一 PDF 后的 #anchor 内部链接仍然可跳转。
-- 用法：pandoc --lua-filter=tools/anchors.lua

local A = '<a%s+id="([^"]+)"></a>'

function RawInline(el)
  if el.format == 'html' then
    local id = el.text:match('^' .. A .. '$')
    if id then
      return pandoc.RawInline('latex', '\\hypertarget{' .. id .. '}{}')
    end
  end
end

function RawBlock(el)
  if el.format == 'html' then
    if el.text:match('^' .. A .. '$') then
      return pandoc.RawBlock('latex', '\\hypertarget{' .. el.text:match(A) .. '}{}')
    end
  end
end
