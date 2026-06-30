import io
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
)

# -------------------------------------------------
# CSV
# -------------------------------------------------

def to_csv(df):

    return df.to_csv(index=False).encode("utf-8")


# -------------------------------------------------
# Excel
# -------------------------------------------------

def to_excel(df):

    output = io.BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Report"
        )

    output.seek(0)

    return output


# -------------------------------------------------
# PDF
# -------------------------------------------------

def to_pdf(df):

    output = io.BytesIO()

    doc = SimpleDocTemplate(
        output,
        pagesize=letter
    )

    data = [list(df.columns)]

    data.extend(df.values.tolist())

    table = Table(data)

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0,0), (-1,0), colors.grey),

            ("TEXTCOLOR",(0,0),(-1,0),colors.white),

            ("GRID",(0,0),(-1,-1),0.5,colors.black),

            ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),

            ("FONTSIZE",(0,0),(-1,-1),8),

        ])

    )

    doc.build([table])

    output.seek(0)

    return output