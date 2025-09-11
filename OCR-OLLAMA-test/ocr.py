from ollama_ocr import OCRProcessor

ocr = OCRProcessor(model_name='minicpm-v:latest')

result = ocr.process_image(
    image_path="output.png",
    format_type=" text"
)
print(result)

#NAME                ID              SIZE      MODIFIED    
#minicpm-v:latest    c92bfad01205    5.5 GB    2 days ago
#gemma3:latest       a2af6cc3eb7f    3.3 GB    2 days ago
#gpt-oss:20b         aa4295ac10c3    13 GB     2 weeks ago
#llava:7b            8dd30f6b0cb1    4.7 GB    About a minute ago
#puyangwang/medgemma-27b-it:q6    f1f80c09f39c    23 GB     19 minutes ago