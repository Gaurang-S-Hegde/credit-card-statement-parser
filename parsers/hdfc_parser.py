from parsers.base_parser import BaseParser
from utils.regex_patterns import find_pattern

class HDFCParser(BaseParser):
    def parse(self):
        return {
            "issuer": "HDFC Bank",
            "card_last_4_digits": find_pattern(r"XXXX\s+(\d{4})", self.text),
            "billing_cycle": find_pattern(r"Statement Period\s*:\s*(.*)", self.text),
            "payment_due_date": find_pattern(r"Payment Due Date\s*:\s*(.*)", self.text),
            "total_amount_due": find_pattern(r"Total Amount Due\s*₹?\s*([\d,]+\.\d{2})", self.text)
        }
