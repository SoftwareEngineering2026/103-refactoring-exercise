import csv
from pathlib import Path

class RecordNotFound(Exception):
    pass

class FundingRaised:
    FIELDS = (
        "permalink",
        "company_name",
        "number_employees",
        "category",
        "city",
        "state",
        "funded_date",
        "raised_amount",
        "raised_currency",
        "round",
    )

    FIELD_INDEXES = {
        field: index for index, field in enumerate(FIELDS)
    }

    FIND_PRIORITY = ("company_name", "city", "state", "round")

    @staticmethod
    def _load_data():
        csv_path = Path(__file__).resolve().parent.parent / "startup_funding.csv"

        with csv_path.open("r", newline="", encoding="utf-8") as csvfile:
            reader = csv.reader(csvfile)
            next(reader)
            return list(reader)

    @staticmethod
    def _row_to_dict(row):
        return dict(zip(FundingRaised.FIELDS, row))

    @staticmethod
    def _matches(row, options):
        for field, value in options.items():
            index = FundingRaised.FIELD_INDEXES.get(field)

            if index is not None and row[index] != value:
                return False

        return True

    @staticmethod
    def where(options=None):
        if options is None:
            options = {}

        rows = FundingRaised._load_data()

        return [
            FundingRaised._row_to_dict(row)
            for row in rows
            if FundingRaised._matches(row, options)
        ]

    @staticmethod
    def find_by(options):
        rows = FundingRaised._load_data()

        for field in FundingRaised.FIND_PRIORITY:
            if field in options:
                for row in rows:
                    if row[FundingRaised.FIELD_INDEXES[field]] == options[field]:
                        return FundingRaised._row_to_dict(row)

        raise RecordNotFound
      
