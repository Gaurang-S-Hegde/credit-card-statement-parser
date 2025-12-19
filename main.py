import sys
import json

from utils.pdf_reader import extract_text_from_pdf
from parsers.hdfc_parser import HDFCParser
from parsers.icici_parser import ICICIParser
from parsers.sbi_parser import SBIParser
from parsers.axis_parser import AxisParser
from parsers.amex_parser import AmexParser

def detect_issuer(text):
    if "HDFC" in text:
        return HDFCParser
    elif "ICICI" in text:
        return ICICIParser
    elif "SBI" in text:
        return SBIParser
    elif "AXIS" in text:
        return AxisParser
    elif "AMERICAN EXPRESS" in text.upper():
        return AmexParser
    else:
        return None

def main(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    parser_class = detect_issuer(text)

    if not parser_class:
        print("Unsupported card issuer")
        return

    parser = parser_class(text)
    data = parser.parse()

    with open("output/parsed_results.json", "w") as f:
        json.dump(data, f, indent=4)

    print("Extraction Successful ✅")
    print(json.dumps(data, indent=4))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <pdf_path>")
    else:
        main(sys.argv[1])
