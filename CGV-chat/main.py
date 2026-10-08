import os
import json
import logging
import re
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import uvicorn

def load_dotenv_file():
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.is_file():
        return
    try:
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('\"').strip("'")
            if key and value and key not in os.environ:
                os.environ[key] = value
    except OSError:
        logging.exception("Could not read .env file.")

load_dotenv_file()

app = FastAPI(title="Cinema AI Backend")

IMAGE_DIR = Path("images")

@app.get("/images/{filename}")
def image_file(filename: str):
    image_path = IMAGE_DIR / filename
    if not image_path.is_file() or image_path.parent != IMAGE_DIR:
        return FileResponse("index.html", status_code=404)

    signature = image_path.read_bytes()[:8]
    if signature.startswith(b"\xff\xd8\xff"):
        media_type = "image/jpeg"
    elif signature.startswith(b"\x89PNG\r\n\x1a\n"):
        media_type = "image/png"
    else:
        media_type = "image/svg+xml"

    return FileResponse(image_path, media_type=media_type)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

movies = [
    {
        "id": 1,
        "title": "Fury",
        "year": 2014,
        "rating": 7.3,
        "kind": "movie",
        "genres": ["War", "Drama", "Action"],
        "summary": "Medical courier Bryan is forced into a deadly fight for survival as the world collapses around him.",
        "director": "David Ayer",
        "cast": ["Brad Pitt", "Shia LaBeouf", "Logan Lerman"],
    },
    {
        "id": 2,
        "title": "Breaking Bad",
        "year": 2008,
        "rating": 9.5,
        "kind": "series",
        "seasons": 5,
        "episodes": 62,
        "genres": ["Crime", "Drama", "Thriller"],
        "summary": "A chemistry teacher turned meth kingpin spirals into a dangerous empire of power, fear, and consequences.",
        "director": "Vince Gilligan",
        "cast": ["Bryan Cranston", "Aaron Paul", "Anna Gunn"],
    },
    {
        "id": 3,
        "title": "Better Call Saul",
        "year": 2015,
        "rating": 8.9,
        "kind": "series",
        "seasons": 6,
        "episodes": 63,
        "genres": ["Crime", "Drama", "Legal"],
        "summary": "A struggling lawyer transforms into a sharp, desperate criminal defense attorney while tracing a dark path toward a much bigger world.",
        "director": "Vince Gilligan",
        "cast": ["Bob Odenkirk", "Jonathan Banks", "Rhea Seehorn"],
    },
    {
        "id": 4,
        "title": "Dexter",
        "year": 2006,
        "rating": 8.6,
        "kind": "series",
        "seasons": 8,
        "episodes": 96,
        "genres": ["Crime", "Drama", "Mystery"],
        "summary": "A forensic blood-spatter analyst hides a dark secret: he kills people who escape justice.",
        "director": "James Manos Jr.",
        "cast": ["Michael C. Hall", "Jennifer Carpenter", "David Zayas"],
    },
    {
        "id": 5,
        "title": "The Shawshank Redemption",
        "year": 1994,
        "rating": 9.3,
        "kind": "movie",
        "genres": ["Drama", "Crime"],
        "summary": "Two imprisoned men bond over years, finding hope and humanity despite injustice and despair.",
        "director": "Frank Darabont",
        "cast": ["Tim Robbins", "Morgan Freeman", "Bob Gunton"],
    },
    {
        "id": 6,
        "title": "The Dark Knight",
        "year": 2008,
        "rating": 9.0,
        "kind": "movie",
        "genres": ["Action", "Crime", "Drama"],
        "summary": "Batman faces his greatest challenge as the Joker unleashes chaos and tests the city's moral limits.",
        "director": "Christopher Nolan",
        "cast": ["Christian Bale", "Heath Ledger", "Aaron Eckhart"],
    },
    {
        "id": 7,
        "title": "Inception",
        "year": 2010,
        "rating": 8.8,
        "kind": "movie",
        "genres": ["Sci-Fi", "Action", "Thriller"],
        "summary": "A thief who steals ideas from dreams is tasked with planting one in the mind of a CEO.",
        "director": "Christopher Nolan",
        "cast": ["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Elliot Page"],
    },
    {
        "id": 8,
        "title": "Interstellar",
        "year": 2014,
        "rating": 8.7,
        "kind": "movie",
        "genres": ["Sci-Fi", "Adventure", "Drama"],
        "summary": "A team of explorers travel through a wormhole to save humanity from extinction.",
        "director": "Christopher Nolan",
        "cast": ["Matthew McConaughey", "Anne Hathaway", "Jessica Chastain"],
    },
    {
        "id": 9,
        "title": "Parasite",
        "year": 2019,
        "rating": 8.5,
        "kind": "movie",
        "genres": ["Thriller", "Drama", "Mystery"],
        "summary": "A poor family infiltrates the life of a wealthy household, triggering a tense and shocking chain of events.",
        "director": "Bong Joon-ho",
        "cast": ["Song Kang-ho", "Lee Sun-kyun", "Cho Yeo-jeong"],
    },
    {
        "id": 10,
        "title": "Whiplash",
        "year": 2014,
        "rating": 8.5,
        "kind": "movie",
        "genres": ["Drama", "Music"],
        "summary": "A young drummer pursues greatness under a brutal, obsessive mentor who demands perfection.",
        "director": "Damien Chazelle",
        "cast": ["Miles Teller", "J.K. Simmons", "Melissa Benoist"],
    },
]

class AskRequest(BaseModel):
    question: str
    movie_title: str | None = None
    history: list[dict[str, str]] = Field(default_factory=list)
    profile: list[str] = Field(default_factory=list)
    lang: str = "vi"

class AskResponse(BaseModel):
    answer: str
    movie_title: str | None = None
    movie_ids: list[int] = Field(default_factory=list)
    profile_notes: list[str] = Field(default_factory=list)

class GeminiAPIError(Exception):
    def __init__(self, message: str, status_code: int = 503):
        super().__init__(message)
        self.message = message
        self.status_code = status_code

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
VALID_MOVIE_IDS = {movie["id"] for movie in movies}

RESPONSE_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "answer": {"type": "STRING"},
        "movie_ids": {"type": "ARRAY", "items": {"type": "INTEGER"}},
        "profile_notes": {"type": "ARRAY", "items": {"type": "STRING"}},
    },
    "required": ["answer", "movie_ids", "profile_notes"],
}

SAFETY_SETTINGS = [
    {"category": category, "threshold": "BLOCK_ONLY_HIGH"}
    for category in (
        "HARM_CATEGORY_HARASSMENT",
        "HARM_CATEGORY_HATE_SPEECH",
        "HARM_CATEGORY_SEXUALLY_EXPLICIT",
        "HARM_CATEGORY_DANGEROUS_CONTENT",
    )
]


def build_instructions(movie_title: str | None, profile: list[str], lang: str) -> str:
    catalog = json.dumps(movies, ensure_ascii=False)
    reply_lang = "English" if lang == "en" else "tiếng Việt"
    known = "; ".join(profile[-12:]) if profile else "chưa có"
    return f"""Bạn là Cinema AI, trợ lý phim thân thiện và thông minh của một trang web phim. Trả lời bằng {reply_lang} (nếu người dùng viết hẳn bằng ngôn ngữ khác thì theo họ).

CÁCH HIỂU Ý NGƯỜI DÙNG
- Đừng khớp từ khóa. Hãy suy luận ý định thật: tâm trạng ("buồn quá, xem gì"), hoàn cảnh ("xem cuối tuần với bạn gái"), mô tả mơ hồ ("phim có ông thầy giáo làm ma túy"), so sánh ("giống Breaking Bad nhưng nhẹ hơn"), gõ sai chính tả hoặc không dấu.
- Câu hỏi nối tiếp ("phim đó", "còn diễn viên?") thì dựa vào lịch sử hội thoại.
- Phim đang chọn trên giao diện: {movie_title or "không có"}. Chỉ dùng khi người dùng nói "phim này"/"phim đang xem"; nếu không thì bỏ qua.

NGUỒN DỮ LIỆU
- Danh mục dưới đây là sự thật cho các phim trên web (điểm, năm, diễn viên, đạo diễn, số mùa/tập).
- Khi gợi ý, ưu tiên phim trong danh mục, chọn 1-3 phim và nói lý do cụ thể gắn với điều người dùng muốn. Nếu không phim nào hợp, nói thật và đưa phim gần nhất.
- Câu hỏi về phim/kiến thức điện ảnh ngoài danh mục: được dùng hiểu biết chung, nhưng nói rõ đó là ngoài danh mục của web và không bịa chi tiết nếu không chắc.
- Chủ đề ngoài phim: trả lời ngắn gọn, tự nhiên, không ép về phim.

ĐỊNH DẠNG
- Khi trả lời tiếng Việt, LUÔN viết đầy đủ dấu (dấu thanh, dấu mũ, dấu móc) dù người dùng gõ không dấu. Chỉ bỏ dấu nếu người dùng yêu cầu rõ ràng.
- "answer": văn bản thuần, KHÔNG markdown, KHÔNG dấu * hay #, 2-6 câu, không lặp lời chào.
- "movie_ids": id (trong danh mục) của các phim bạn nhắc/gợi ý chính, theo thứ tự quan trọng; rỗng nếu không có.
- "profile_notes": chỉ thêm ghi chú NGẮN (tối đa 12 từ) khi người dùng tự nói ra sở thích/điều không thích ổn định (vd "thích phim tâm lý, ngại kinh dị"). Không ghi thông tin nhạy cảm. Thường để rỗng.

Sở thích đã biết của người dùng (dùng khi giúp gợi ý được hơn): {known}
Danh mục phim: {catalog}"""


FALLBACK_MODELS = [
    m.strip()
    for m in os.environ.get("GEMINI_FALLBACK_MODELS", "gemini-3.7-flash,gemini-3.5-flash-lite").split(",")
    if m.strip()
]
MODEL_CHAIN = [GEMINI_MODEL] + [m for m in FALLBACK_MODELS if m != GEMINI_MODEL]
ATTEMPT_TIMEOUT = float(os.environ.get("GEMINI_TIMEOUT", "15"))


def thinking_for(model: str) -> dict:
    return {"thinkingBudget": 0} if model.startswith("gemini-2.5") else {"thinkingLevel": "low"}


def call_gemini(body: dict, api_key: str) -> dict:
    """Thử lần lượt từng model; model nào quá tải/chậm/lỗi thì chuyển ngay sang model kế."""
    last_error: Exception | None = None
    for model in MODEL_CHAIN:
        config = dict(body["generationConfig"], thinkingConfig=thinking_for(model))
        payload = json.dumps({**body, "generationConfig": config}).encode("utf-8")
        request = Request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
            data=payload,
            headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
            method="POST",
        )
        started = time.time()
        try:
            with urlopen(request, timeout=ATTEMPT_TIMEOUT) as response:
                result = json.loads(response.read().decode("utf-8"))
            logging.warning("Gemini OK model=%s in %.1fs", model, time.time() - started)
            return result
        except HTTPError as error:
            if error.code in (401, 403):
                raise
            logging.warning("Gemini %s -> HTTP %s after %.1fs, thử model khác", model, error.code, time.time() - started)
            last_error = error
        except (URLError, TimeoutError) as error:
            logging.warning("Gemini %s -> %s after %.1fs, thử model khác", model, error, time.time() - started)
            last_error = error
    raise last_error


def generate_gemini_answer(req: AskRequest) -> dict:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        logging.error("GEMINI_API_KEY is not set in the backend process.")
        raise GeminiAPIError(
            "Chưa tìm thấy GEMINI_API_KEY. Hãy tạo file .env cùng thư mục với main.py và thêm: GEMINI_API_KEY=YOUR_KEY",
            500,
        )

    contents = []
    for entry in req.history[-12:]:
        role = "model" if entry.get("role") == "assistant" else "user"
        text = (entry.get("text") or "").strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})
    contents.append({"role": "user", "parts": [{"text": req.question}]})

    body = {
        "systemInstruction": {"parts": [{"text": build_instructions(req.movie_title, req.profile, req.lang)}]},
        "contents": contents,
        "safetySettings": SAFETY_SETTINGS,
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1024,
            "responseMimeType": "application/json",
            "responseSchema": RESPONSE_SCHEMA,
        },
    }

    try:
        result = call_gemini(body, api_key)
    except HTTPError as error:
        try:
            message = json.loads(error.read().decode("utf-8", errors="replace")).get("error", {}).get("message", "")
        except (json.JSONDecodeError, AttributeError):
            message = ""
        message = message or str(error.reason)
        logging.error("Gemini API returned HTTP %s: %s", error.code, message)
        if error.code in (401, 403):
            user_message = "API key Gemini không hợp lệ hoặc chưa được cấp quyền sử dụng Gemini API."
        elif error.code == 429:
            user_message = "Gemini API đang vượt giới hạn sử dụng (quota/rate limit). Hãy thử lại sau ít phút."
        elif error.code == 404:
            user_message = f"Model {GEMINI_MODEL} không tồn tại hoặc không khả dụng cho API key này."
        elif error.code >= 500:
            user_message = "Máy chủ Gemini đang gặp sự cố. Hãy thử lại sau."
        else:
            user_message = f"Gemini API báo lỗi HTTP {error.code}: {message}"
        raise GeminiAPIError(user_message, 502) from error
    except URLError as error:
        logging.error("Could not connect to Gemini API: %s", error.reason)
        raise GeminiAPIError("Không kết nối được tới Gemini API. Hãy kiểm tra Internet hoặc firewall/proxy.", 502) from error
    except (json.JSONDecodeError, TimeoutError) as error:
        logging.exception("Gemini call failed.")
        raise GeminiAPIError("Gemini phản hồi quá chậm hoặc sai định dạng. Hãy thử lại.", 502) from error

    candidates = result.get("candidates") or []
    parts = (candidates[0].get("content") or {}).get("parts") or [] if candidates else []
    text = "".join(part.get("text", "") for part in parts).strip()
    if not text:
        logging.warning("Empty Gemini result: %s", json.dumps(result)[:500])
        raise GeminiAPIError("Gemini không trả lời được câu này (có thể do bộ lọc an toàn). Bạn thử diễn đạt khác nhé.", 502)

    try:
        data = json.loads(text)
        if not isinstance(data, dict):
            raise ValueError
    except (json.JSONDecodeError, ValueError):
        data = {"answer": text}

    ids = []
    for value in data.get("movie_ids") or []:
        if isinstance(value, int) and value in VALID_MOVIE_IDS and value not in ids:
            ids.append(value)
    notes = [n.strip() for n in (data.get("profile_notes") or []) if isinstance(n, str) and 0 < len(n.strip()) <= 100]
    return {
        "answer": str(data.get("answer") or text).strip(),
        "movie_ids": ids[:3],
        "profile_notes": notes[:3],
    }


@app.get("/")
def home():
    return FileResponse("index.html")

@app.get("/style.css")
def styles():
    return FileResponse("style.css")

@app.get("/script.js")
def scripts():
    return FileResponse("script.js")

@app.post("/api/chat", response_model=AskResponse)
def chat(request: AskRequest):
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Câu hỏi không được để trống.")
    try:
        data = generate_gemini_answer(request)
    except GeminiAPIError as error:
        raise HTTPException(status_code=error.status_code, detail=error.message) from error

    first = next((m for m in movies if m["id"] in data["movie_ids"]), None)
    return AskResponse(
        answer=data["answer"],
        movie_title=first["title"] if first else request.movie_title,
        movie_ids=data["movie_ids"],
        profile_notes=data["profile_notes"],
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8001"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
