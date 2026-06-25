<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>ComicStoreGuy Video Maker</title>
  <style>
    :root { color-scheme: dark; }
    body { margin:0; font-family: Arial, Helvetica, sans-serif; background: radial-gradient(circle at top, #173657, #06101d 60%); color:#fff; }
    .wrap { max-width: 900px; margin: 36px auto; padding: 0 18px; }
    .card { background: rgba(10, 25, 43, .94); border:1px solid #25415e; border-radius:22px; padding:30px; box-shadow:0 18px 60px rgba(0,0,0,.35); }
    .brand { display:flex; gap:18px; align-items:center; margin-bottom:18px; }
    .brand img { width:112px; height:112px; object-fit:contain; background:#fff; border-radius:18px; padding:8px; }
    h1 { margin:0; font-size:34px; }
    p { color:#c8d8e9; line-height:1.5; }
    label { display:block; margin-top:20px; font-weight:700; }
    input, select, textarea { width:100%; box-sizing:border-box; margin-top:8px; border-radius:12px; border:1px solid #3a5674; background:#07111d; color:#fff; padding:14px; font-size:16px; }
    textarea { min-height:90px; resize:vertical; }
    button { width:100%; margin-top:26px; border:0; border-radius:14px; padding:16px; font-size:18px; font-weight:800; cursor:pointer; background:#74d7ff; color:#05101b; }
    button:disabled { opacity:.65; cursor:wait; }
    .hint { margin-top:7px; color:#aebfd2; font-size:14px; }
    .alert { background:#5d1724; border:1px solid #ff7182; border-radius:12px; padding:13px; margin:14px 0; color:#fff; }
    #status { display:none; margin-top:18px; background:#123454; border:1px solid #2f689a; border-radius:12px; padding:14px; }
    .spinner { display:inline-block; width:16px; height:16px; border:3px solid rgba(255,255,255,.35); border-top-color:white; border-radius:50%; animation:spin 1s linear infinite; vertical-align:-3px; margin-right:8px; }
    @keyframes spin { to { transform:rotate(360deg); } }
    .grid { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
    @media (max-width: 720px) { .grid { grid-template-columns:1fr; } .brand { display:block; } .brand img { margin-bottom:12px; } }
  </style>
</head>
<body>
  <main class="wrap">
    <section class="card">
      <div class="brand">
        <img src="{{ url_for('static', filename='logo.png') }}" alt="ComicStoreGuy logo">
        <div>
          <h1>ComicStoreGuy Video Maker</h1>
          <p>Create a vertical social video from up to 30 comic images. The final MP4 is capped at 20 seconds and includes your logo, optional caption, music, and a call-to-action ending.</p>
        </div>
      </div>

      {% with messages = get_flashed_messages() %}
        {% if messages %}
          {% for message in messages %}<div class="alert">{{ message }}</div>{% endfor %}
        {% endif %}
      {% endwith %}

      <form id="videoForm" action="{{ url_for('generate') }}" method="post" enctype="multipart/form-data">
        <label for="zip_file">ZIP file of comic images</label>
        <input id="zip_file" type="file" name="zip_file" accept=".zip" required>
        <div class="hint">Accepted inside ZIP: JPG, JPEG, PNG, WEBP. Maximum 30 images.</div>

        <div class="grid">
          <div>
            <label for="music_choice">Built-in music style</label>
            <select id="music_choice" name="music_choice">
              <option value="upbeat">Upbeat</option>
              <option value="heroic">Heroic</option>
              <option value="dramatic">Dramatic</option>
              <option value="retro">Retro</option>
              <option value="chill">Chill</option>
            </select>
            <div class="hint">Placeholder royalty-free tones are generated during deployment.</div>
          </div>
          <div>
            <label for="music_file">Or upload your own MP3</label>
            <input id="music_file" type="file" name="music_file" accept=".mp3,audio/mpeg">
            <div class="hint">Optional. Uploaded MP3 overrides the built-in music choice.</div>
          </div>
        </div>

        <label for="caption">Bottom caption</label>
        <textarea id="caption" name="caption" maxlength="180" placeholder="Example: New arrivals are live now at ComicStoreGuy.com"></textarea>
        <div class="hint">Leave blank for no bottom text.</div>

        <button id="submitBtn" type="submit">Generate Video</button>
        <div id="status"><span class="spinner"></span>Generating your video. This can take 1–3 minutes on Render. Keep this browser tab open.</div>
      </form>
    </section>
  </main>

  <script>
    const form = document.getElementById('videoForm');
    const btn = document.getElementById('submitBtn');
    const statusBox = document.getElementById('status');
    form.addEventListener('submit', () => {
      btn.disabled = true;
      btn.textContent = 'Generating...';
      statusBox.style.display = 'block';
    });
  </script>
</body>
</html>
