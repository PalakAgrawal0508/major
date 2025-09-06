import os
from reportlab.platypus import SimpleDocTemplate, Preformatted
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

from utils.NameObfuscation import deobfuscate_code, detect_language
from utils.controlFlow import detect_fake_conditions, deobfuscate_control_flow
from utils.stringEncryption import detect_and_decrypt_strings, deobfuscate_strings

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_as_pdf(filename, content):
    """Save given code as a PDF file."""
    pdf_path = os.path.join(OUTPUT_DIR, filename)
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    flowables = [Preformatted(content, styles["Code"])]
    doc.build(flowables)
    print(f"✅ Saved {pdf_path}")


def main():
    # Read file list from z.txt
    with open("z.txt", "r") as f:
        files = [line.strip() for line in f if line.strip()]

    for filename in files:
        try:
            language = detect_language(filename)
            if language == "unknown":
                print(f"Skipping {filename} (unknown extension)")
                continue

            with open(filename, "r") as code_file:
                code = code_file.read()

            # Step 1: Apply Name Deobfuscation
            deobf_code = deobfuscate_code(code, language=language)

            # Step 2: Detect Control Flow Obfuscation
            findings = detect_fake_conditions(deobf_code)
            if findings:
                print(f"🔍 {filename}: Possible Control Flow Obfuscation Detected:")
                for f in findings:
                    print("   ", f)

            # Step 3: Apply Control Flow Deobfuscation
            deobf_code = deobfuscate_control_flow(deobf_code)

            # Step 4: Detect String Encryption
            string_findings = detect_and_decrypt_strings(deobf_code)
            if string_findings:
                print(f"🔍 {filename}: Possible Encrypted Strings Detected:")
                for s in string_findings:
                    print(f"   At pos {s['position']} → {s['decrypted']}")

            # Step 5: Apply String Decryption
            final_code = deobfuscate_strings(deobf_code)

            # Save output as PDF
            base_name = os.path.splitext(os.path.basename(filename))[0]
            new_filename = f"{base_name}_deobf.pdf"
            save_as_pdf(new_filename, final_code)

        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")


if __name__ == "__main__":
    main()
