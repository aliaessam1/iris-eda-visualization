"""Build a small anonymous PDF summary without third-party dependencies."""

from pathlib import Path


OUTPUT = Path(__file__).resolve().parents[1] / "docs" / "portfolio_summary.pdf"


def escape_pdf_text(value: str) -> str:
    return value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def text_line(x: int, y: int, size: int, value: str) -> str:
    return f"BT /F1 {size} Tf {x} {y} Td ({escape_pdf_text(value)}) Tj ET"


def main() -> None:
    lines = [
        text_line(72, 728, 20, "Iris Exploratory Data Analysis and Visualization"),
        text_line(72, 690, 12, "Project summary"),
        text_line(72, 660, 11, "Objective: explore the Iris dataset and identify measurements that distinguish species."),
        text_line(72, 626, 12, "Methods"),
        text_line(90, 602, 11, "- Class-wise histograms and boxplots for distribution comparison"),
        text_line(90, 580, 11, "- Pairplots and a correlation matrix for feature-relationship analysis"),
        text_line(90, 558, 11, "- 3D scatter plots for multi-feature separation exploration"),
        text_line(72, 522, 12, "Key finding"),
        text_line(90, 498, 11, "Petal length and petal width provide the clearest separation among Iris species."),
        text_line(72, 462, 12, "Reproducibility"),
        text_line(90, 438, 11, "The accompanying notebook loads the canonical dataset through scikit-learn."),
    ]
    stream = "\n".join(lines).encode("ascii")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream",
    ]
    output = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for number, body in enumerate(objects, start=1):
        offsets.append(len(output))
        output.extend(f"{number} 0 obj\n".encode("ascii"))
        output.extend(body)
        output.extend(b"\nendobj\n")
    xref_offset = len(output)
    output.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_offset}\n%%EOF\n".encode("ascii"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(output)


if __name__ == "__main__":
    main()

