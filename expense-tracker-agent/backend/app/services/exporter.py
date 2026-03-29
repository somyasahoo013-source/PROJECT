from io import BytesIO

from openpyxl import Workbook
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def export_expenses_to_excel(expenses: list) -> bytes:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Expenses"
    sheet.append(["Date", "Merchant", "Category", "Amount", "Source"])

    for expense in expenses:
        sheet.append([expense.expense_date.isoformat(), expense.merchant, expense.category.name if expense.category else "Uncategorized", float(expense.amount), expense.source])

    buffer = BytesIO()
    workbook.save(buffer)
    return buffer.getvalue()


def export_summary_to_pdf(expenses: list) -> bytes:
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    pdf.setTitle("Expense Summary")
    pdf.drawString(50, 760, "Expense Tracker Agent Report")
    pdf.drawString(50, 740, f"Transactions: {len(expenses)}")
    pdf.drawString(50, 720, f"Total Spend: ${sum(float(expense.amount) for expense in expenses):,.2f}")

    y = 690
    for expense in expenses[:20]:
        pdf.drawString(50, y, f"{expense.expense_date.isoformat()} | {expense.merchant} | ${float(expense.amount):,.2f}")
        y -= 18
        if y < 50:
            pdf.showPage()
            y = 760

    pdf.save()
    return buffer.getvalue()
