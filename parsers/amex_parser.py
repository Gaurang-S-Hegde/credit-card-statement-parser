from parsers.base_parser import BaseParser
from utils.regex_patterns import find_pattern

class AmexParser(BaseParser):
    def parse(self):
        return {
            "issuer": "American Express",
            "card_last_4_digits": find_pattern(r"Ending\s+(\d{4})", self.text),
            "billing_cycle": find_pattern(r"Billing Period\s*(.*)", self.text),
            "payment_due_date": find_pattern(r"Payment Due Date\s*(.*)", self.text),
            "total_amount_due": find_pattern(r"Total Balance\s*₹?\s*([\d,]+\.\d{2})", self.text)
        }
