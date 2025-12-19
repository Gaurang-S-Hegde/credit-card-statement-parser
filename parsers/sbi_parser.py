from parsers.base_parser import BaseParser
from utils.regex_patterns import find_pattern

class SBIParser(BaseParser):
    def parse(self):
        return {
            "issuer": "SBI Card",
            "card_last_4_digits": find_pattern(r"XXXX\s+XXXX\s+XXXX\s+(\d{4})", self.text),
            "billing_cycle": find_pattern(r"Statement Period\s*(.*)", self.text),
            "payment_due_date": find_pattern(r"Payment Due Date\s*(.*)", self.text),
            "total_amount_due": find_pattern(r"Total Amount Due\s*₹?\s*([\d,]+\.\d{2})", self.text)
        }
