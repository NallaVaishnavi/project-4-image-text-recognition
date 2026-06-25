import cv2
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image = cv2.imread("images/sample.jpg")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

data = pytesseract.image_to_data(
    gray,
    output_type=pytesseract.Output.DICT
)

print("Detected Text with Confidence:\n")

for i in range(len(data["text"])):

    text = data["text"][i]

    if text.strip() != "":

        conf = int(float(data["conf"][i]))

        print(f"Text: {text} | Confidence: {conf}")

        if conf >= 80:

            x = data["left"][i]
            y = data["top"][i]
            w = data["width"][i]
            h = data["height"][i]

            cv2.rectangle(
                image,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

cv2.imwrite("output/detected.jpg", image)

print("\nOutput image saved successfully!")