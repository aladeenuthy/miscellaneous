import openpyxl as xl
from openpyxl.chart import BarChart, Reference


def process_workbook(filename):
    wb = xl.load_workbook(filename)  # loading workbook
    sheet = wb["Sheet1"]  # Accessing sheet

    """
    Below we are making calculations on data we already have in the excel file and putting them into new cells
     
    """

    for row in range(2, sheet.max_row + 1):
        cell = sheet.cell(row, 3)  # Accessing cells
        corrected_price = cell.value * 0.9  # calculation
        corrected_price_cell = sheet.cell(row, 4)  # Accessing new cells
        corrected_price_cell.value = corrected_price  # setting values to new cells

    """
    Below we are referencing the cells and values to create a barchart for
    """
    values = Reference(sheet,
                       min_row=2,
                       max_row=sheet.max_row,
                       min_col=4,
                       max_col=4
                       )
    chart = BarChart()
    chart.add_data(values)
    sheet.add_chart(chart, "e5")

    wb.save(filename)


process_workbook("transaction.xlsx")  # The excel file must be in the same directory as the program
