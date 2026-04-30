from flask import Blueprint, render_template, request
from app.utils.image_handler import process_image
from app.utils.celebrity_detector import CelebrityDetector
from app.utils.qa_engine import QAEngine
import base64

main = Blueprint("main", __name__)

detector = CelebrityDetector()
qa = QAEngine()

@main.route("/", methods=["GET", "POST"])
def index():
    print("ROUTE HIT", request.method)

    player_info = ""
    result_img_data = ""
    answer = ""

    if request.method == "POST":
        action = request.form.get("action")

        # IMAGE UPLOAD
        if action == "upload":
            image_file = request.files.get("image")

            if image_file:
                print("STEP 1")

                img_bytes, face_box = process_image(image_file)
                print("STEP 2")

                player_info = detector.identify(img_bytes)
                print("STEP 3 DONE")

                if face_box:
                    result_img_data = base64.b64encode(img_bytes).decode()

        # QUESTION
        elif action == "ask":
            question = request.form.get("question")
            player_info = request.form.get("player_info")
            result_img_data = request.form.get("result_img_data")

            answer = qa.ask_about_celebrity(player_info, question)

    return render_template(
        "index.html",
        player_info=player_info,
        result_img_data=result_img_data,
        answer=answer
    )