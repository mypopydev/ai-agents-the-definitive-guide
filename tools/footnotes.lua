-- 恢复章末脚注：原书 `<div data-type="footnotes">` 里每条以
-- `<sup><a href="...#idNNNN-marker">N</a></sup>` 上标编号开头，编号可点回正文；
-- convert_en.py 对 `sup` 只取文本（:101-102），编号被压成行首普通数字段落。
-- 这里识别「前导 `<a id="idNNNN">` 锚点 + 行首数字 + 题名链接」的段落，
-- 输出 \textsuperscript{\hyperref[idNNNN-marker]{N}} 并保留正文与题名链接。
-- 全书 9 个章共 29 条，marker 一律为 `<footnote_id>-marker`。
-- 用法：pandoc --lua-filter=tools/footnotes.lua（仅挂 PDF 链）

local MARKERS = {}
local f = io.open('review/en/footnotes.json', 'r')
if f then
  local s = f:read('*a')
  f:close()
  for k, v in s:gmatch('"(id%d+)":%s*"([^"]+)"') do MARKERS[k] = v end
end

local function escape(s)
  s = s:gsub('\\', '\001')
  s = s:gsub('([{}%%#$&_])', '\\%1')
  s = s:gsub('\001', '\\textbackslash{}')
  return s
end

local function inlines_to_latex(inlines)
  local out = {}
  for _, el in ipairs(inlines) do
    local t = el.t
    if t == 'Str' then
      out[#out + 1] = escape(el.text)
    elseif t == 'Space' or t == 'SoftBreak' or t == 'LineBreak' then
      out[#out + 1] = ' '
    elseif t == 'Strong' then
      out[#out + 1] = '\\textbf{' .. inlines_to_latex(el.content) .. '}'
    elseif t == 'Emph' then
      out[#out + 1] = '\\emph{' .. inlines_to_latex(el.content) .. '}'
    elseif t == 'Code' then
      out[#out + 1] = '\\texttt{' .. escape(el.text) .. '}'
    elseif t == 'Link' then
      out[#out + 1] = '\\href{' .. escape(el.target) .. '}{'
        .. inlines_to_latex(el.content) .. '}'
    elseif t == 'RawInline' then
      -- <a id> 锚点残余交由 anchors.lua 处理，这里不进正文
    elseif el.content then
      out[#out + 1] = inlines_to_latex(el.content)
    else
      out[#out + 1] = escape(pandoc.utils.stringify(el))
    end
  end
  return table.concat(out)
end

function Para(el)
  local fid = nil
  for _, x in ipairs(el.content) do
    if x.t == 'RawInline' and x.format == 'html' then
      local m = x.text:match('^<a%s+id="(id%d+)">$')
      if m then fid = m break end
    end
    if x.t == 'Str' or x.t == 'Strong' then break end
  end
  if not fid then return nil end
  local marker = MARKERS[fid]
  if not marker then return nil end
  local num, start = nil, nil
  for i, x in ipairs(el.content) do
    if x.t == 'Str' and x.text:match('^%d+$') then
      num, start = x.text, i
      break
    end
  end
  if not num then return nil end
  local rest = pandoc.List()
  for i = start + 1, #el.content do rest:insert(el.content[i]) end
  if #rest > 0 and rest[1].t == 'Space' then rest:remove(1) end
  return pandoc.RawBlock('latex',
    '\\protect\\phantomsection\\label{' .. fid .. '}{}% \n'
    .. '\\noindent\\textsuperscript{\\hyperref[' .. marker .. ']{'
    .. num .. '}}\\, ' .. inlines_to_latex(rest) .. '\\par')
end
