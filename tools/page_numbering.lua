-- 卷首（标题页、目录、赞誉、推荐序、前言、致谢）用小写罗马数字，
-- 正文从第 1 章起用阿拉伯数字并从 1 开始。
--
-- pandoc 的 ctexbook 模板把 \frontmatter/\mainmatter 固定在目录前后，
-- \mainmatter 从「赞誉」起就切成阿拉伯 1，于是卷首与正文连续编号。
-- 这里只在页码层面切换：第一个块前改回罗马并接着目录的 vi 之后，
-- 第一个「第 N 章」标题前切回阿拉伯（自动重置为 1）。
-- 章标题、目录生成、书签与 \addcontentsline 均不改动。
-- 用法：pandoc --lua-filter=tools/page_numbering.lua（仅挂 PDF 链）

local function is_body_chapter(el)
  if el.t ~= 'Header' then return false end
  return pandoc.utils.stringify(el.content):match('^第%s*%d+%s*章') ~= nil
end

local switched = false

function Blocks(blocks)
  local out = pandoc.List()
  for _, b in ipairs(blocks) do
    if not switched and is_body_chapter(b) then
      out:insert(pandoc.RawBlock('latex', '\\clearpage\\pagenumbering{arabic}'))
      switched = true
    end
    out:insert(b)
  end
  return out
end
