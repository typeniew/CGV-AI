const translations = {
  vi: {
    trending_now: "Đang thịnh hành",
    film: "Phim",
    genre_horror: "Kinh dị",
    genre_sci_fi: "Khoa học viễn tưởng",
    more_info: "Thông tin",
    top_10_this_week: "Top 10 Tuần Này",
    view_all: "Xem tất cả",
    assistant: "Trợ lý",
    welcome_message:
      "Xin chào! Tôi có thể gợi ý phim, so sánh phim, hoặc nói về các phim trong trang này.",
    ask_placeholder: "Hỏi về phim...",
    cgv_vietnam: "CGV Việt Nam",
    cgv_note:
      "Rạp CGV Việt Nam - thông tin rạp và phim đang được cập nhật trong hệ thống demo phim.",
    ask_ai: "Hỏi AI",
  },

  en: {
    trending_now: "TRENDING NOW",
    film: "Film",
    genre_horror: "Horror",
    genre_sci_fi: "Sci-Fi",
    more_info: "More Info",
    top_10_this_week: "Top 10 This Week",
    view_all: "View all",
    assistant: "Assistant",
    welcome_message:
      "Hello! I can recommend movies, compare films, or talk about movies on this page.",
    ask_placeholder: "Ask about movies...",
    cgv_vietnam: "CGV Vietnam",
    cgv_note:
      "CGV Vietnam cinemas - cinema info and movie details are updated in this demo system.",
    ask_ai: "Ask AI",
  },
};


/* =========================================================
   MOVIE IMAGES
   ========================================================= */

const movieImageBase = "./images";

const movieImageFiles = {
  "better-call-saul": "better-call-saul.png",
  "breaking-bad": "breaking-bad.png",
  "dark-knight": "dark-knight.png",
  dexter: "dexter.png",
  fury: "fury.png",
  inception: "inception.png",
  interstellar: "interstellar.png",
  parasite: "parasite.png",
  "shawshank-redemption": "shawshank-redemption.png",
  whiplash: "whiplash.png",
};

function buildMovieAsset(filename) {
  return `${movieImageBase}/${movieImageFiles[filename]}`;
}


/* =========================================================
   MOVIE DATA
   ========================================================= */

const movies = [
  {
    id: 1,
    title: "Fury",
    originalTitle: "Fury",
    year: 2014,
    rating: 7.3,
    kind: "movie",
    genres: ["War", "Drama", "Action"],
    director: "David Ayer",
    cast: ["Brad Pitt", "Shia LaBeouf", "Logan Lerman"],
    summary:
      "Medical courier Bryan is forced into a deadly fight for survival as the world collapses around him.",
    poster: buildMovieAsset("fury"),
    background: buildMovieAsset("fury"),
    label: "Trending",
    aliases: [
      "fury",
      "tank",
      "tanks",
      "war movie",
      "battle tank",
    ],
  },

  {
    id: 2,
    title: "Breaking Bad",
    originalTitle: "Breaking Bad",
    year: 2008,
    rating: 9.5,
    kind: "series",
    seasons: 5,
    episodes: 62,
    genres: ["Crime", "Drama", "Thriller"],
    director: "Vince Gilligan",
    cast: ["Bryan Cranston", "Aaron Paul", "Anna Gunn"],
    summary:
      "A chemistry teacher turned meth kingpin spirals into a dangerous empire of power, fear, and consequences.",
    poster: buildMovieAsset("breaking-bad"),
    background: buildMovieAsset("breaking-bad"),
    label: "Top Rated",
    aliases: [
      "breaking bad",
      "bad",
      "walter white",
      "heisenberg",
      "meth",
      "chemistry",
    ],
  },

  {
    id: 3,
    title: "Better Call Saul",
    originalTitle: "Better Call Saul",
    year: 2015,
    rating: 8.9,
    kind: "series",
    seasons: 6,
    episodes: 63,
    genres: ["Crime", "Drama", "Legal"],
    director: "Vince Gilligan",
    cast: ["Bob Odenkirk", "Jonathan Banks", "Rhea Seehorn"],
    summary:
      "A struggling lawyer transforms into a sharp, desperate criminal defense attorney while tracing a dark path toward a much bigger world.",
    poster: buildMovieAsset("better-call-saul"),
    background: buildMovieAsset("better-call-saul"),
    label: "Critics Choice",
    aliases: [
      "better call saul",
      "saul",
      "lawyer",
      "criminal defense",
    ],
  },

  {
    id: 4,
    title: "Dexter",
    originalTitle: "Dexter",
    year: 2006,
    rating: 8.6,
    kind: "series",
    seasons: 8,
    episodes: 96,
    genres: ["Crime", "Drama", "Mystery"],
    director: "James Manos Jr.",
    cast: ["Michael C. Hall", "Jennifer Carpenter", "David Zayas"],
    summary:
      "A forensic blood-spatter analyst hides a dark secret: he kills people who escape justice.",
    poster: buildMovieAsset("dexter"),
    background: buildMovieAsset("dexter"),
    label: "Popular",
    aliases: [
      "dexter",
      "killer",
      "blood spatter",
      "dark secret",
    ],
  },

  {
    id: 5,
    title: "The Shawshank Redemption",
    originalTitle: "The Shawshank Redemption",
    year: 1994,
    rating: 9.3,
    kind: "movie",
    genres: ["Drama", "Crime"],
    director: "Frank Darabont",
    cast: ["Tim Robbins", "Morgan Freeman", "Bob Gunton"],
    summary:
      "Two imprisoned men bond over years, finding hope and humanity in the face of injustice and despair.",
    poster: buildMovieAsset("shawshank-redemption"),
    background: buildMovieAsset("shawshank-redemption"),
    label: "Classic",
    aliases: [
      "shawshank",
      "shawshank redemption",
      "prison",
      "hope",
    ],
  },

  {
    id: 6,
    title: "The Dark Knight",
    originalTitle: "The Dark Knight",
    year: 2008,
    rating: 9.0,
    kind: "movie",
    genres: ["Action", "Crime", "Drama"],
    director: "Christopher Nolan",
    cast: ["Christian Bale", "Heath Ledger", "Aaron Eckhart"],
    summary:
      "Batman faces his greatest challenge as the Joker unleashes chaos and tests the city's moral limits.",
    poster: buildMovieAsset("dark-knight"),
    background: buildMovieAsset("dark-knight"),
    label: "Action",
    aliases: [
      "dark knight",
      "batman",
      "joker",
      "gotham",
    ],
  },

  {
    id: 7,
    title: "Inception",
    originalTitle: "Inception",
    year: 2010,
    rating: 8.8,
    kind: "movie",
    genres: ["Sci-Fi", "Action", "Thriller"],
    director: "Christopher Nolan",
    cast: [
      "Leonardo DiCaprio",
      "Joseph Gordon-Levitt",
      "Elliot Page",
    ],
    summary:
      "A thief who steals ideas from dreams is tasked with planting one in the mind of a CEO.",
    poster: buildMovieAsset("inception"),
    background: buildMovieAsset("inception"),
    label: "Mind-bending",
    aliases: [
      "inception",
      "dream",
      "dreams",
      "lucid",
    ],
  },

  {
    id: 8,
    title: "Interstellar",
    originalTitle: "Interstellar",
    year: 2014,
    rating: 8.7,
    kind: "movie",
    genres: ["Sci-Fi", "Adventure", "Drama"],
    director: "Christopher Nolan",
    cast: [
      "Matthew McConaughey",
      "Anne Hathaway",
      "Jessica Chastain",
    ],
    summary:
      "A team of explorers travel through a wormhole to save humanity from extinction.",
    poster: buildMovieAsset("interstellar"),
    background: buildMovieAsset("interstellar"),
    label: "Epic",
    aliases: [
      "interstellar",
      "space",
      "wormhole",
      "galaxy",
    ],
  },

  {
    id: 9,
    title: "Parasite",
    originalTitle: "Parasite",
    year: 2019,
    rating: 8.5,
    kind: "movie",
    genres: ["Thriller", "Drama", "Mystery"],
    director: "Bong Joon-ho",
    cast: [
      "Song Kang-ho",
      "Lee Sun-kyun",
      "Cho Yeo-jeong",
    ],
    summary:
      "A poor family infiltrates the life of a wealthy household, triggering a tense and shocking chain of events.",
    poster: buildMovieAsset("parasite"),
    background: buildMovieAsset("parasite"),
    label: "Award Winner",
    aliases: [
      "parasite",
      "rich family",
      "class struggle",
      "poverty",
    ],
  },

  {
    id: 10,
    title: "Whiplash",
    originalTitle: "Whiplash",
    year: 2014,
    rating: 8.5,
    kind: "movie",
    genres: ["Drama", "Music"],
    director: "Damien Chazelle",
    cast: [
      "Miles Teller",
      "J.K. Simmons",
      "Melissa Benoist",
    ],
    summary:
      "A young drummer pursues greatness under a brutal, obsessive mentor who demands perfection.",
    poster: buildMovieAsset("whiplash"),
    background: buildMovieAsset("whiplash"),
    label: "Music",
    aliases: [
      "whiplash",
      "drummer",
      "music",
      "perfection",
    ],
  },
];


/* =========================================================
   TEXT NORMALIZATION / MOVIE DETECTION
   ========================================================= */

function normalizeText(value) {
  return String(value || "")
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function detectMovieFromQuery(question) {
  const query = normalizeText(question);

  if (!query) {
    return null;
  }

  for (const movie of movies) {
    const combined = [
      movie.title,
      ...(movie.aliases || []),
    ];

    if (
      combined.some((keyword) => {
        const normalizedKeyword = normalizeText(keyword);

        return (
          normalizedKeyword.includes(query) ||
          query.includes(normalizedKeyword)
        );
      })
    ) {
      return movie;
    }
  }

  return null;
}


/* =========================================================
   GLOBAL STATE
   ========================================================= */

let currentLang = "vi";
let currentIndex = 0;
let conversationMovieId = movies[0].id;

const conversationHistory = [];

/* Bộ nhớ sở thích: AI ghi chú, trình duyệt lưu, lần sau gửi lại */
const PROFILE_KEY = "cinemaAiProfile";

function loadProfile() {
  try {
    const data = JSON.parse(localStorage.getItem(PROFILE_KEY));
    return Array.isArray(data) ? data : [];
  } catch (e) {
    return [];
  }
}

function saveProfile(newNotes) {
  if (!newNotes || !newNotes.length) return;
  const merged = [...new Set([...loadProfile(), ...newNotes])].slice(-12);
  try {
    localStorage.setItem(PROFILE_KEY, JSON.stringify(merged));
  } catch (e) {}
}

function selectMovieById(id) {
  const index = movies.findIndex((item) => item.id === id);
  if (index < 0) return;
  currentIndex = index;
  conversationMovieId = id;
  renderFeaturedMovie();
  renderMovieGrid();
}


/* =========================================================
   DOM ELEMENTS
   ========================================================= */

const heroPoster = document.getElementById("heroPoster");
const featuredTitle = document.getElementById("featured-title");
const featuredRating = document.getElementById("featured-rating");
const featuredYear = document.getElementById("featured-year");
const featuredSummary = document.getElementById("featured-summary");

const movieGrid = document.getElementById("movieGrid");

const modal = document.getElementById("movieModal");

const openChatBtn = document.getElementById("openChat");
const chatMini = document.getElementById("chatMini");
const closeChatBtn = document.getElementById("closeChat");

const sendChatBtn = document.getElementById("sendChat");
const chatInput = document.getElementById("chatInput");
const chatBody = document.getElementById("chatBody");

const modalTitle = document.getElementById("modalTitle");
const modalScore = document.getElementById("modalScore");
const modalMeta = document.getElementById("modalMeta");
const modalSummary = document.getElementById("modalSummary");
const modalTags = document.getElementById("modalTags");
const modalPoster = document.getElementById("modalPoster");

const modalClose = document.getElementById("modalClose");
const modalBackdrop = document.getElementById("modalBackdrop");

const moreInfoBtn = document.getElementById("moreInfoBtn");
const askAboutMovieBtn = document.getElementById("askAboutMovie");


/* =========================================================
   LANGUAGE
   ========================================================= */

function updateLanguageUI() {
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.dataset.i18n;

    if (translations[currentLang][key]) {
      el.textContent = translations[currentLang][key];
    }
  });

  document
    .querySelectorAll("[data-i18n-placeholder]")
    .forEach((el) => {
      const key = el.dataset.i18nPlaceholder;

      if (translations[currentLang][key]) {
        el.placeholder = translations[currentLang][key];
      }
    });

  renderFeaturedMovie();
  renderMovieGrid();
  updateChatPlaceholder();
}

function updateChatPlaceholder() {
  const key = translations[currentLang].ask_placeholder;
  chatInput.placeholder = key;
}


/* =========================================================
   GENRE / KIND LABELS
   ========================================================= */

const genreLabels = {
  vi: {
    War: "Chiến tranh",
    Drama: "Chính kịch",
    Action: "Hành động",
    Crime: "Tội phạm",
    Thriller: "Giật gân",
    Legal: "Pháp lý",
    Mystery: "Bí ẩn",
    "Sci-Fi": "Khoa học viễn tưởng",
    Adventure: "Phiêu lưu",
    Music: "Âm nhạc",
  },
  en: {},
};

function genreLabel(genre) {
  return genreLabels[currentLang]?.[genre] || genre;
}

function kindLabel(movie) {
  if (currentLang === "en") {
    return movie.kind === "series" ? "Series" : "Film";
  }
  return movie.kind === "series" ? "Phim bộ" : "Phim lẻ";
}


/* =========================================================
   FEATURED MOVIE
   ========================================================= */

function renderFeaturedMovie() {
  const movie = movies[currentIndex];

  if (!movie) {
    return;
  }

  featuredTitle.textContent = movie.title;
  featuredRating.textContent = movie.rating.toFixed(1);
  featuredYear.textContent = movie.year;
  featuredSummary.textContent = movie.summary;

  const tail = document.getElementById("featured-tail");
  if (tail) {
    tail.innerHTML = "";
    [kindLabel(movie), ...movie.genres.map(genreLabel)].forEach((text) => {
      const sep = document.createElement("span");
      sep.className = "separator";
      sep.textContent = "•";
      const item = document.createElement("span");
      item.textContent = text;
      tail.append(sep, item);
    });
  }

  heroPoster.style.backgroundImage =
    `url('${movie.background}')`;
}


/* =========================================================
   MOVIE GRID
   ========================================================= */

function renderMovieGrid() {
  movieGrid.innerHTML = "";

  movies.forEach((movie, index) => {
    const card = document.createElement("button");

    card.type = "button";
    card.className =
      "movie-card" +
      (index === currentIndex ? " active" : "");

    card.setAttribute("data-index", index);

    card.innerHTML = `
      <div
        class="poster"
        style="background-image: url('${movie.poster}')"
      ></div>

      <div class="card-content">
        <div class="card-top">
          <span class="rating-pill">
            <span class="star">★</span>
            ${movie.rating.toFixed(1)}
          </span>
        </div>

        <div class="movie-name">
          ${movie.title}
        </div>
      </div>
    `;

    card.addEventListener("click", () => {
      currentIndex = index;
      conversationMovieId = movie.id;

      renderFeaturedMovie();
      renderMovieGrid();
    });

    movieGrid.appendChild(card);
  });
}


/* =========================================================
   MOVIE MODAL
   ========================================================= */

function openMovieModal(movie) {
  if (!movie) {
    return;
  }

  modalTitle.textContent = movie.title;
  modalScore.textContent = movie.rating.toFixed(1);

  modalPoster.style.backgroundImage =
    `url('${movie.poster}')`;

  const metaParts = [
    movie.year,
    movie.kind === "series"
      ? `${movie.seasons} ${currentLang === "en" ? "seasons" : "mùa"}`
      : kindLabel(movie),
    ...movie.genres.map(genreLabel),
  ];

  modalMeta.innerHTML = metaParts
    .map((item) => `<span>${item}</span>`)
    .join("");

  modalSummary.textContent = movie.summary;

  modalTags.innerHTML = "";

  movie.genres.forEach((genre) => {
    const tag = document.createElement("span");

    tag.className = "tag";
    tag.textContent = genreLabel(genre);

    modalTags.appendChild(tag);
  });

  modal.classList.remove("hidden");
}

function closeMovieModal() {
  modal.classList.add("hidden");
}


/* =========================================================
   CURRENT MOVIE
   ========================================================= */

function setCurrentMovieByIndex(index) {
  if (index < 0 || index >= movies.length) {
    return;
  }

  currentIndex = index;
  conversationMovieId = movies[index].id;

  renderFeaturedMovie();
  renderMovieGrid();
}


/* =========================================================
   LANGUAGE BUTTONS
   ========================================================= */

document
  .querySelectorAll(".lang-btn")
  .forEach((btn) => {
    btn.addEventListener("click", () => {
      document
        .querySelectorAll(".lang-btn")
        .forEach((item) =>
          item.classList.remove("active")
        );

      btn.classList.add("active");

      currentLang = btn.dataset.lang;

      updateLanguageUI();
    });
  });


/* =========================================================
   SLIDER
   ========================================================= */

document
  .querySelector(".slider-arrow.left")
  .addEventListener("click", () => {
    currentIndex =
      (currentIndex - 1 + movies.length) %
      movies.length;

    conversationMovieId =
      movies[currentIndex].id;

    renderFeaturedMovie();
    renderMovieGrid();
  });

document
  .querySelector(".slider-arrow.right")
  .addEventListener("click", () => {
    currentIndex =
      (currentIndex + 1) %
      movies.length;

    conversationMovieId =
      movies[currentIndex].id;

    renderFeaturedMovie();
    renderMovieGrid();
  });


/* =========================================================
   MODAL EVENTS
   ========================================================= */

moreInfoBtn.addEventListener("click", () => {
  openMovieModal(movies[currentIndex]);
});

modalClose.addEventListener(
  "click",
  closeMovieModal
);

modalBackdrop.addEventListener(
  "click",
  closeMovieModal
);


/* =========================================================
   ASK AI ABOUT CURRENT MOVIE
   ========================================================= */

askAboutMovieBtn.addEventListener("click", () => {
  const movie = movies[currentIndex];

  if (!movie) {
    return;
  }

  conversationMovieId = movie.id;

  closeMovieModal();
  openChatMini();

  chatInput.focus();

  chatInput.value =
    currentLang === "en"
      ? `Tell me about the movie ${movie.title}.`
      : `Hãy giới thiệu phim ${movie.title}.`;

  sendChatBtn.click();
});


/* =========================================================
   CHAT OPEN / CLOSE
   ========================================================= */

function openChatMini() {
  chatMini.classList.add("open");
}

function closeChatMini() {
  chatMini.classList.remove("open");
}

openChatBtn.addEventListener(
  "click",
  openChatMini
);

closeChatBtn.addEventListener(
  "click",
  closeChatMini
);


/* =========================================================
   CHAT MESSAGE
   ========================================================= */

function addMessage(text, type = "bot") {
  const msg = document.createElement("div");
  msg.className = `chat-message ${type}`;

  const span = document.createElement("span");
  span.className = "chat-text";
  span.textContent = text;
  msg.appendChild(span);

  chatBody.appendChild(msg);
  chatBody.scrollTop = chatBody.scrollHeight;
  return msg;
}

function addAssistantMessage(text, movieIds = []) {
  const msg = addMessage(text, "bot");

  if (movieIds.length) {
    const chips = document.createElement("div");
    chips.className = "chat-chips";

    movieIds.forEach((id) => {
      const movie = movies.find((item) => item.id === id);
      if (!movie) return;

      const chip = document.createElement("button");
      chip.type = "button";
      chip.className = "chat-chip";
      chip.textContent = `${movie.title} ★${movie.rating.toFixed(1)}`;
      chip.addEventListener("click", () => {
        selectMovieById(id);
        openMovieModal(movie);
      });
      chips.appendChild(chip);
    });

    msg.appendChild(chips);
    chatBody.scrollTop = chatBody.scrollHeight;
  }
}


/* =========================================================
   CALL BACKEND / GEMINI
   ========================================================= */

async function askAi(question, movie, history) {
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        question,
        movie_title: movie?.title || null,
        history: history.slice(-10),
        profile: loadProfile(),
        lang: currentLang,
      }),
    });

    let result = {};
    try {
      result = await response.json();
    } catch (jsonError) {
      console.error("Không thể đọc JSON từ backend:", jsonError);
    }

    if (!response.ok) {
      throw new Error(
        result?.detail || `Máy chủ AI trả về lỗi HTTP ${response.status}.`
      );
    }
    if (!result.answer) {
      throw new Error("AI không trả về nội dung trả lời.");
    }

    return {
      ok: true,
      answer: result.answer,
      movieIds: result.movie_ids || [],
      profileNotes: result.profile_notes || [],
    };
  } catch (error) {
    console.error("Cinema AI error:", error);

    const text =
      error instanceof TypeError
        ? "⚠️ Không thể kết nối tới máy chủ Cinema AI. Hãy kiểm tra bạn đã chạy main.py và đang truy cập qua http://localhost:8001."
        : `⚠️ ${error.message || "Không thể kết nối với máy chủ AI."}`;

    return { ok: false, answer: text, movieIds: [], profileNotes: [] };
  }
}


/* =========================================================
   SEND CHAT
   ========================================================= */

let chatBusy = false;

sendChatBtn.addEventListener("click", async () => {
  const question = chatInput.value.trim();
  if (!question || chatBusy) return;

  chatBusy = true;
  chatInput.value = "";
  addMessage(question, "user");

  const movie =
    movies.find((item) => item.id === conversationMovieId) ||
    movies[currentIndex];
  const history = conversationHistory.slice(-10);
  conversationHistory.push({ role: "user", text: question });

  const typing = addMessage("…", "bot typing");
  const result = await askAi(question, movie, history);
  typing.remove();

  addAssistantMessage(result.answer, result.movieIds);

  if (result.ok) {
    conversationHistory.push({ role: "assistant", text: result.answer });
    saveProfile(result.profileNotes);
    if (result.movieIds.length) selectMovieById(result.movieIds[0]);
  } else {
    conversationHistory.pop();
  }

  chatBusy = false;
});


/* =========================================================
   ENTER TO SEND
   ========================================================= */

chatInput.addEventListener(
  "keydown",
  (event) => {
    if (event.key === "Enter") {
      event.preventDefault();
      sendChatBtn.click();
    }
  }
);


/* =========================================================
   INITIALIZE
   ========================================================= */

renderFeaturedMovie();
renderMovieGrid();
updateLanguageUI();