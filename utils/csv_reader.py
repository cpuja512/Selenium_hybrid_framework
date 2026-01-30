import csv

class CsvReader:
    @staticmethod
    def read_csv(filepath):
        '''
        This function will read a CSV file and return 
        its content as a list of dictionaries.
        Each dictionary represents a row with column headers as keys.
        '''
        data = []
        with open(filepath, mode='r', newline='', encoding='utf-8') as csvfile:
            csvreader = csv.DictReader(csvfile)
            for row in csvreader:
                data.append(row)
        return data