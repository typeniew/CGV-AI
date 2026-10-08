<!DOCTYPE html>
<html lang="vi">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Cinema AI</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="style.css" />
  </head>
  <body>
    <div class="page-shell">
      <header class="hero">
        <div class="hero-overlay"></div>

        <nav class="topbar">
          <div class="lang-switch" aria-label="Language switch">
            <button class="lang-btn active" data-lang="vi">VI</button>
            <span class="lang-divider">|</span>
            <button class="lang-btn" data-lang="en">EN</button>
          </div>
        </nav>

        <div class="hero-content">
          <div class="hero-left">
            <div class="eyebrow">
              <span class="eyebrow-number">#01</span>
              <span class="eyebrow-text" data-i18n="trending_now">TRENDING NOW</span>
            </div>

            <h1 class="movie-title" id="featured-title">Resident Evil</h1>

            <div class="meta-row">
              <span class="star">★</span>
              <span id="featured-rating">7.3</span>
              <span id="featured-year">2026</span>
              <span class="meta-tail" id="featured-tail"></span>
            </div>

            <p class="summary" id="featured-summary">
              Medical courier Bryan unwillingly finds himself fighting for survival as one
              fatef...
            </p>

            <div class="actions">
              <button class="primary-btn" id="moreInfoBtn" data-i18n="more_info">
                More Info
              </button>
            </div>
          </div>

          <div class="hero-right">
            <div class="hero-poster" id="heroPoster"></div>
          </div>
        </div>

        <div class="slider">
          <button class="slider-arrow left" aria-label="Previous">&#8249;</button>
          <div class="progress-track">
            <div class="progress-fill"></div>
          </div>
          <button class="slider-arrow right" aria-label="Next">&#8250;</button>
        </div>
      </header>

      <main class="main-content">
        <section class="row-header">
          <h2 data-i18n="top_10_this_week">Top 10 This Week</h2>
          <button class="view-all" data-i18n="view_all">View all</button>
        </section>

        <section class="movie-grid" id="movieGrid"></section>
      </main>
    </div>

    <aside class="chat-mini" id="chatMini">
      <div class="chat-header">
        <div class="chat-brand">
          <span class="chat-icon">AI</span>
          <span data-i18n="assistant">Assistant</span>
        </div>
        <button class="chat-close" id="closeChat">×</button>
      </div>

      <div class="chat-body" id="chatBody">
        <div class="chat-message bot">
          <span data-i18n="welcome_message">Xin chào! Tôi có thể gợi ý phim, so sánh phim, hoặc nói về các phim trong web này.</span>
        </div>
      </div>

      <div class="chat-input-wrap">
        <input
          id="chatInput"
          type="text"
          placeholder="Ask about movies..."
          data-i18n-placeholder="ask_placeholder"
        />
        <button id="sendChat">Send</button>
      </div>
    </aside>

    <button class="floating-ai" id="openChat">
      <span class="ai-chip">AI</span>
    </button>

    <div class="modal hidden" id="movieModal">
      <div class="modal-backdrop" id="modalBackdrop"></div>
      <div class="modal-card">
        <button class="modal-close" id="modalClose">×</button>
        <div class="modal-content">
          <div class="modal-poster" id="modalPoster"></div>
          <div class="modal-info">
            <div class="modal-title-row">
              <h3 id="modalTitle">Resident Evil</h3>
              <span class="modal-score" id="modalScore">7.3</span>
            </div>

            <div class="modal-meta" id="modalMeta"></div>
            <p class="modal-summary" id="modalSummary"></p>

            <div class="modal-tags" id="modalTags"></div>

            <div class="cgv-box">
              <div class="cgv-header" data-i18n="cgv_vietnam">CGV Vietnam</div>
              <p data-i18n="cgv_note">
                Rạp CGV Việt Nam - thông tin rạp và phim đang được cập nhật trong hệ thống cinematic demo.
              </p>
            </div>

            <div class="modal-actions">
              <button class="ai-btn" id="askAboutMovie" data-i18n="ask_ai">Ask AI</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <script src="script.js"></script>
  </body>
</html>
