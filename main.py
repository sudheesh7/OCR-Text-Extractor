from preprocessing.image_preprocessing import preprocess_image, find_speech_bubbles
from ocr.speech_bubble_ocr import ocr_speech_bubbles
from nlp.dialogue_processing import segment_dialogues
from utils.file_utils import save_text

def process_image(image_path, output_path):
    orig_img, thresh_img = preprocess_image(image_path)
    bubble_boxes = find_speech_bubbles(thresh_img)
    texts = ocr_speech_bubbles(orig_img, bubble_boxes)
    dialogues = segment_dialogues(texts)
    save_text(dialogues, output_path)

if __name__ == "__main__":
    process_image("data/sample_comic_page.jpg", "output/dialogues.txt")
    print("Processing complete. Dialogues saved to output/dialogues.txt.")
