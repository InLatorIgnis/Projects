import json
from openocr import OpenOCR

keywords = ["TABLE", "Characteristics", "Placebo", "Citicoline", "P"]  # extend as needed


engine = OpenOCR()
img_path = 'pubmed_article1.pdf'
result, elapse = engine(img_path)

output = "output.txt"
with open(output, "w", encoding="utf-8") as f:
    for r in result:
        


        ocr_str = r
        _, json_part = ocr_str.split("\t", 1)
        data = json.loads(json_part)

        # Sort by top-left y to get top-to-bottom order
        rows = {}
        for item in data:
            y = item['points'][0][1]
            # Round Y to nearest 5 px to group
            y_key = round(y / 5) * 5
            rows.setdefault(y_key, []).append(item)

        # Sort rows by Y position
        sorted_rows = sorted(rows.items(), key=lambda r: r[0])

    
        
        
        lines = []
        for item in data:
            text = item["transcription"]
            x_pos = item['points'][0][0]  # top-left x
            line = " " * (x_pos // 10) + text  # your spacing
            lines.append(line)

        

        # final_text is now merged but spacing preserved
        final_text = "\n".join(lines)
        f.write(final_text+"\n\n")

        print("OCR result saved to", output)
