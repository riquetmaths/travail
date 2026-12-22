-- Bouton « Code » des documents Quarto : copie du .qmd dans la page (en base64, sans incidence sur le HTML).
-- Activation, dans l'en-tête YAML du document, sous « html: » :
--     filters:
--       - ../../../communs/source-qmd.lua
-- Le bouton et le panneau sont créés par communs/scripts-cours-qmd.html, stylés par communs/preamble-cours-qmd.html.
function Pandoc(doc)
  local chemin = quarto.doc.input_file
  local f = assert(io.open(chemin, "rb"))
  local source = f:read("*a")
  f:close()
  doc.blocks:insert(pandoc.RawBlock("html",
    '<script type="text/plain" id="source-qmd" data-nom="' .. pandoc.path.filename(chemin) .. '">'
    .. quarto.base64.encode(source) .. "</script>"))
  return doc
end
