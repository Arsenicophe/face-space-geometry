"""Finitions du poster : QR code vers le PDF en ligne, et métadonnées du PDF.

    python poster/finalize.py qr        # écrit poster/assets/qr_poster.svg (segno requis)
    python poster/finalize.py meta FICHIER.pdf   # remplace les métadonnées du PDF

Les métadonnées écrites remplacent celles de l'outil d'export (navigateur) :
auteurs, titre, sujet, mots-clés, créateur et producteur.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
POSTER_URL = "https://drive.google.com/file/d/1sq7JPoGjI-7axOei9CB9OYLNw_1mg8pb/view?usp=sharing"
AUTHORS = "Benaidara Arsène MEKONDION, Lonceny KEITA"
META = {
    "/Title": "How algorithms shape the space of faces",
    "/Author": AUTHORS,
    "/Subject": "Face recognition algorithms, before and after AI. Group G07, Master Informatique, "
                "Aix-Marseille Université, SRD 2026/27. Expert: Stéphane AYACHE",
    "/Keywords": "face recognition, metric learning, loss functions, embedding geometry, "
                 "Eigenfaces, ArcFace, CelebA",
    "/Creator": AUTHORS,
    "/Producer": AUTHORS,
}


def make_qr() -> Path:
    import segno

    out = HERE / "assets" / "qr_poster.svg"
    segno.make(POSTER_URL, error="m").save(out, scale=10, border=2, dark="#14213d")
    print("écrit", out)
    return out


def set_metadata(pdf: Path) -> None:
    from pypdf import PdfReader, PdfWriter

    writer = PdfWriter(clone_from=PdfReader(pdf))
    writer._info = None  # retire le dictionnaire d'informations d'origine
    if "/Metadata" in writer._root_object:  # métadonnées XMP (Canva, etc.)
        del writer._root_object["/Metadata"]
    writer.compress_identical_objects(remove_identicals=False, remove_orphans=True)
    writer.add_metadata(META)
    tmp = pdf.with_suffix(".tmp.pdf")
    with open(tmp, "wb") as f:
        writer.write(f)
    tmp.replace(pdf)
    print("métadonnées remplacées dans", pdf)


if __name__ == "__main__":
    if sys.argv[1:2] == ["qr"]:
        make_qr()
    elif sys.argv[1:2] == ["meta"] and len(sys.argv) == 3:
        set_metadata(Path(sys.argv[2]))
    else:
        raise SystemExit(__doc__)
