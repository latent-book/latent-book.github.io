# Latent Book
[Read online](https://latent-book.github.io/) · [Specification](https://github.com/latent-book/specification) · [The Latent Book Manifesto](https://github.com/latent-book/manifesto)

This static site includes a snapshot of the manifesto. Run `python3 sync.py` with the manifesto checkout alongside this repository to refresh both prompts. Publish the updated index.html on main. No reader account or external script is required.

A workflow compares the snapshot with the manifesto release named in .github/workflows/validate.yml. When the manifesto changes, update that ref and the footer link in index.html.
