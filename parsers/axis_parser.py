from parsers.base_parser import BaseParser
from utils.regex_patterns import find_pattern

class AxisParser(BaseParser):
    def parse(self):
        return {
            "issuer": "Axis Bank",
            "card_last_4_digits": find_pattern(r"XXXX\s*(\d{4})", self.text),
            "billing_cycle": find_pattern(r"Statement Cycle\s*:\s*(.*)", self.text),
            "payment_due_date": find_pattern(r"Payment Due Date\s*:\s*(.*)", self.text),
            "total_amount_due": find_pattern(r"Amount Due\s*₹?\s*([\d,]+\.\d{2})", self.text)
        }
