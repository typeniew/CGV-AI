import os
import json
import logging
import re
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import uvicorn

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

class AskResponse(BaseModel):
    answer: str
    movie_title: str | None = None

def find_movie(title: str | None):
    if not title:
        return None
    title_lower = title.lower().strip()
    for movie in movies:
        if movie["title"].lower() == title_lower:
            return movie
    for movie in movies:
        if title_lower in movie["title"].lower():
            return movie
    return None

def find_movie_in_question(question: str):
    query = question.lower()
    aliases = {
        "fury": ["fury", "tank", "tanks"],
        "breaking bad": ["breaking bad", "bad", "walter white", "heisenberg"],
        "better call saul": ["better call saul", "saul"],
        "dexter": ["dexter"],
        "the shawshank redemption": ["shawshank"],
        "the dark knight": ["dark knight", "batman", "joker"],
        "inception": ["inception", "dream"],
        "interstellar": ["interstellar", "space", "wormhole"],
        "parasite": ["parasite"],
        "whiplash": ["whiplash", "drummer"],
    }
    for movie in movies:
        title = movie["title"].lower()
        aliases.setdefault(title, [title])
    for title, keywords in aliases.items():
        if any(re.search(r"(?<!\w)" + re.escape(keyword) + r"(?!\w)", query) for keyword in keywords):
            return find_movie(title)
    return None

def generate_gemini_answer(question: str, movie_title: str | None, history: list[dict[str, str]]):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        logging.error("GEMINI_API_KEY is not set in the backend process.")
        return None

    selected = find_movie_in_question(question) or find_movie(movie_title)
    catalog = json.dumps(movies, ensure_ascii=False)
    movie_context = selected["title"] if selected else "No movie selected; this is a general conversation."
    instructions = f"""Bạn là Cinema AI, trợ lý trò chuyện tự nhiên và hữu ích. Luôn trả lời bằng tiếng Việt.
Trả lời đúng trọng tâm câu hỏi mới nhất, linh hoạt theo ngữ cảnh hội thoại; không lặp lời chào hay câu mời hỏi chung ở mọi lượt.
Bạn có thể trò chuyện về chủ đề bất kỳ, không ép mọi câu chuyện thành chủ đề phim.
Với dữ kiện phim, chỉ sử dụng danh mục dưới đây; không bịa thông tin. Nếu danh mục không có dữ kiện được hỏi, hãy nói rõ điều đó.
Dùng lịch sử hội thoại để hiểu câu hỏi nối tiếp như “phim đó”, “còn diễn viên thì sao”. Chỉ đổi phim khi người dùng nêu phim khác.
Phim đang được chọn trên giao diện: {movie_context}
Danh mục phim: {catalog}"""
    contents = []
    for entry in history[-10:]:
        role = "model" if entry.get("role") == "assistant" else "user"
        text = entry.get("text", "")
        if role == "user" or entry.get("role") == "assistant":
            if text.strip():
                contents.append({"role": role, "parts": [{"text": text}]})
    contents.append({"role": "user", "parts": [{"text": question}]})
    payload = json.dumps({
        "systemInstruction": {"parts": [{"text": instructions}]},
        "contents": contents,
    }).encode("utf-8")
    request = Request(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=" + api_key,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=20) as response:
            result = json.loads(response.read().decode("utf-8"))
        return result["candidates"][0]["content"]["parts"][0]["text"].strip()
    except HTTPError as error:
        try:
            error_body = json.loads(error.read().decode("utf-8"))
            message = error_body.get("error", {}).get("message", "")
        except (UnicodeDecodeError, json.JSONDecodeError, AttributeError):
            message = ""
        logging.error(
            "Gemini API returned HTTP %s: %s",
            error.code,
            message or error.reason,
        )
        return None
    except URLError as error:
        logging.error("Could not connect to Gemini API: %s", error.reason)
        return None
    except (KeyError, IndexError, json.JSONDecodeError, TypeError):
        logging.exception("Gemini returned an unexpected response.")
        return None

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
    answer = generate_gemini_answer(request.question, request.movie_title, request.history)
    if not answer:
        raise HTTPException(
            status_code=503,
            detail="AI chưa sẵn sàng. Hãy kiểm tra GEMINI_API_KEY và kết nối tới Gemini.",
        )
    return AskResponse(answer=answer, movie_title=request.movie_title)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8001"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)