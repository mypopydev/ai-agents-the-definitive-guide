-- 把译文中的 <a id="..."></a> 原始 HTML 锚点转成 LaTeX \label 目标，
-- 使合并成单一 PDF 后的 #anchor 内部链接仍然可跳转。
--
-- Pandoc 3.15 会把 <a id="X"></a> 拆成两个 RawInline('html')：
-- '<a id="X">' 与 '</a>'；旧版要求单节点完整标签，永不匹配。
-- 更关键的是 Pandoc 把 [文字](#X) 输出为 \hyperref[X]{文字}，它引用
-- \label{X}；而 \hypertarget{X}{} 只定义 \hyperlink{X}{} 的目标，两者
-- 不配套（实测仍是 Hyper reference undefined、/GoTo 为 0）。故这里输出
-- Pandoc 原生属性语法同款 \protect\phantomsection\label{X}{}，并吞掉
-- 紧随的 </a>，避免原始 HTML 进入 LaTeX。
-- 用法：pandoc --lua-filter=tools/anchors.lua

local OPEN = '^<a%s+id="([^"]+)">$'
local FULL = '^<a%s+id="([^"]+)"></a>$'
local CLOSE = '^</a>$'

local function target(id)
  return '\\protect\\phantomsection\\label{' .. id .. '}{}'
end

function RawInline(el)
  if el.format == 'html' then
    local id = el.text:match(OPEN)
    if id then return pandoc.RawInline('latex', target(id)) end
    if el.text:match(CLOSE) then return {} end
  end
end

function RawBlock(el)
  if el.format == 'html' then
    local id = el.text:match(OPEN) or el.text:match(FULL)
    if id then return pandoc.RawBlock('latex', target(id)) end
    if el.text:match(CLOSE) then return {} end
  end
end
