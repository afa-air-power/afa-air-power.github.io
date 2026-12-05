.PHONY: pdf serve

pdf:
	python3 scripts/render_pdf.py

serve:
	python3 -m http.server 8000
