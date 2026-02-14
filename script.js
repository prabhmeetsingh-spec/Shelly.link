const startBtn = document.getElementById('startBtn');
const noBtn = document.getElementById('noBtn');
const yesBtn = document.getElementById('yesBtn');
const s1 = document.getElementById('screen1');
const s2 = document.getElementById('screen2');
const s3 = document.getElementById('final-message');
const canvas = document.getElementById('fireworks');
const ctx = canvas.getContext('2d');

// Step 1: Click start to go to the question
startBtn.onclick = () => {
    s1.classList.add('hidden');
    s2.classList.remove('hidden');
};

// Step 2: Make the "No" button run away
function moveNo() {
    // Calculate random position within screen bounds
    const x = Math.random() * (window.innerWidth - noBtn.offsetWidth);
    const y = Math.random() * (window.innerHeight - noBtn.offsetHeight);
    
    noBtn.style.left = `${x}px`;
    noBtn.style.top = `${y}px`;
}

noBtn.addEventListener('mouseover', moveNo);
noBtn.addEventListener('touchstart', (e) => { e.preventDefault(); moveNo(); });

// Step 3: Success! Trigger Skyshots
yesBtn.onclick = () => {
    s2.classList.add('hidden');
    s3.classList.remove('hidden');
    document.body.style.backgroundColor = "#000"; // Dark for fireworks
    startFireworks();
};

function startFireworks() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    const particles = [];

    function createParticle() {
        if (Math.random() < 0.1) {
            const x = Math.random() * canvas.width;
            const y = Math.random() * canvas.height / 2;
            const color = `hsl(${Math.random() * 360}, 100%, 70%)`;
            for (let i = 0; i < 30; i++) {
                particles.push({
                    x, y, color,
                    vx: Math.random() * 5 - 2.5,
                    vy: Math.random() * 5 - 2.5,
                    life: 100
                });
            }
        }
    }

    function update() {
        ctx.fillStyle = 'rgba(0, 0, 0, 0.1)';
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        particles.forEach((p, i) => {
            p.x += p.vx;
            p.y += p.vy;
            p.life--;
            ctx.fillStyle = p.color;
            ctx.beginPath();
            ctx.arc(p.x, p.y, 2, 0, Math.PI * 2);
            ctx.fill();
            if (p.life <= 0) particles.splice(i, 1);
        });
        createParticle();
        requestAnimationFrame(update);
    }
    update();
}