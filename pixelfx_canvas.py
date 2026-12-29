"""
pixelfx_canvas.py — Procedural Pixel-Art Visuals (Inspired by patch-gg/pixelfx)
===============================================================================
A zero-dependency HTML5 procedural pixel-art canvas rendered at crisp low-res
pixel scale with Arwin's bold 60-30-10 colors (#1E3A8A deep blue, #F97316 orange,
#F7F9FC off-white). Move your mouse or click to spawn pixel sparks!
Respects prefers-reduced-motion for accessibility.
"""

PIXELFX_HERO_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background: transparent;
    overflow: hidden;
    font-family: 'Space Grotesk', system-ui, sans-serif;
  }
  .fx-wrap {
    position: relative;
    width: 100%;
    height: 150px;
    border-radius: 14px;
    overflow: hidden;
    border: 3px solid #1E3A8A;
    background-color: #172554;
    cursor: crosshair;
  }
  canvas {
    width: 100%;
    height: 100%;
    display: block;
    image-rendering: pixelated;
    image-rendering: crisp-edges;
  }
  .fx-label {
    position: absolute;
    bottom: 10px;
    right: 12px;
    background: #F97316;
    color: #0F172A;
    font-size: 11px;
    font-weight: 700;
    padding: 4px 9px;
    border-radius: 5px;
    pointer-events: none;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }
</style>
</head>
<body>
  <div class="fx-wrap" id="wrap" title="Click or move mouse for PixelFX sparks">
    <canvas id="fx"></canvas>
    <div class="fx-label">PixelFX Interactive Canvas — Click to Spark</div>
  </div>
  <script>
    const canvas = document.getElementById('fx');
    const ctx = canvas.getContext('2d');
    const wrap = document.getElementById('wrap');

    // Low-res pixel grid for crisp retro game-design aesthetic (PixelFX style)
    const PIXEL_SCALE = 5;
    let W = 0, H = 0;

    function resize() {
      W = Math.max(64, Math.floor(wrap.clientWidth / PIXEL_SCALE));
      H = Math.max(24, Math.floor(wrap.clientHeight / PIXEL_SCALE));
      canvas.width = W;
      canvas.height = H;
    }
    resize();
    window.addEventListener('resize', resize);

    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // Bold palette — no washed-out colors
    const BG_COLOR = '#172554';
    const GRID_BLUE = '#1E3A8A';
    const SPARK_COLORS = ['#F97316', '#FB923C', '#F7F9FC', '#3B82F6'];

    const particles = [];

    function spawnBurst(gx, gy, count) {
      for (let i = 0; i < count; i++) {
        const angle = Math.random() * Math.PI * 2;
        const speed = 0.25 + Math.random() * 1.1;
        particles.push({
          x: gx,
          y: gy,
          vx: Math.cos(angle) * speed,
          vy: Math.sin(angle) * speed - 0.35,
          life: 18 + Math.floor(Math.random() * 24),
          maxLife: 42,
          size: Math.random() > 0.7 ? 2 : 1,
          color: SPARK_COLORS[Math.floor(Math.random() * SPARK_COLORS.length)]
        });
      }
    }

    // Seed ambient embers across the pixel canvas
    function spawnAmbient() {
      particles.push({
        x: Math.random() * W,
        y: H - 1,
        vx: (Math.random() - 0.5) * 0.25,
        vy: -(0.18 + Math.random() * 0.38),
        life: 32 + Math.floor(Math.random() * 35),
        maxLife: 67,
        size: Math.random() > 0.8 ? 2 : 1,
        color: Math.random() > 0.25 ? '#F97316' : '#F7F9FC'
      });
    }

    wrap.addEventListener('pointerdown', (e) => {
      const rect = wrap.getBoundingClientRect();
      const gx = (e.clientX - rect.left) / PIXEL_SCALE;
      const gy = (e.clientY - rect.top) / PIXEL_SCALE;
      spawnBurst(gx, gy, 22);
    });

    let lastMove = 0;
    wrap.addEventListener('pointermove', (e) => {
      if (reducedMotion) return;
      const now = performance.now();
      if (now - lastMove < 55) return;
      lastMove = now;
      const rect = wrap.getBoundingClientRect();
      const gx = (e.clientX - rect.left) / PIXEL_SCALE;
      const gy = (e.clientY - rect.top) / PIXEL_SCALE;
      spawnBurst(gx, gy, 4);
    });

    let frame = 0;
    function tick() {
      frame++;
      // Solid deep-blue background
      ctx.fillStyle = BG_COLOR;
      ctx.fillRect(0, 0, W, H);

      // Subtle crisp pixel checkerboard accent band at the bottom
      ctx.fillStyle = GRID_BLUE;
      for (let x = 0; x < W; x += 4) {
        for (let y = 0; y < H; y += 4) {
          if (((x + y) / 4) % 2 === 0) {
            ctx.fillRect(x, y, 2, 2);
          }
        }
      }

      if (!reducedMotion && frame % 4 === 0 && particles.length < 95) {
        spawnAmbient();
      }

      for (let i = particles.length - 1; i >= 0; i--) {
        const p = particles[i];
        p.x += p.vx;
        p.y += p.vy;
        p.vy += 0.012;
        p.life--;
        if (p.life <= 0) {
          particles.splice(i, 1);
          continue;
        }
        ctx.fillStyle = p.color;
        ctx.fillRect(Math.round(p.x), Math.round(p.y), p.size, p.size);
      }

      if (!reducedMotion) {
        requestAnimationFrame(tick);
      }
    }

    // Initial crisp burst
    spawnBurst(W * 0.25, H * 0.5, 14);
    spawnBurst(W * 0.75, H * 0.5, 14);
    tick();
  </script>
</body>
</html>
"""
