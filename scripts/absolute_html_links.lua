-- Rewrites relative *.html links to absolute URLs on the published site.
-- Used for PDF only: PDF viewers do not resolve paths like index.html against
-- the GitHub Pages root, so the footer Index link (and cross-document links)
-- would otherwise be dead while https:// Source links still work.
--
-- Metadata: qr-site-url (trailing slash optional; defaults to the published
-- site root).

local DEFAULT_SITE = "https://rmahfoud.github.io/quant-research/"

function Pandoc(doc)
  local site = pandoc.utils.stringify(doc.meta["qr-site-url"] or "")
  if site == "" then
    site = DEFAULT_SITE
  end
  if not site:match("/$") then
    site = site .. "/"
  end

  return doc:walk({
    Link = function(link)
      if link.target:match("^[%w_]+%.html") then
        link.target = site .. link.target
        return link
      end
    end,
  })
end
