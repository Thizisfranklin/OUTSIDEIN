# Editable presentation source

The primary editable source is `../OutsideIn_Executive.pptx`: native PowerPoint text, charts, embedded chart workbooks and speaker notes. This directory includes the original JS builder, numerical data JSON and workbook annotation script for provenance. The JS builder was authored using the ChatGPT artifact-tool presentation runtime; it depends on that runtime and its installed helper path, so it is not a portable standalone Node package. To update the deck outside that runtime, edit the PPTX directly in PowerPoint or LibreOffice.
