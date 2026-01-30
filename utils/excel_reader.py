from openpyxl import load_workbook

class ExcelReader:
    @staticmethod
    def read_excel(file_path):

        '''
        This function will read an excel and return 
         its content as a list of dictionaries.
        Each dictionary represents a row with column headers as keys.'''

        workbook = load_workbook(filename=file_path)
        sheet = workbook.active
        data = []
        headers = [cell.value for cell in sheet[1]]
        for row in sheet.iter_rows(min_row=2, values_only=True):
            row_data = {headers[i]: row[i] for i in range(len(headers))}
            data.append(row_data)
        return data