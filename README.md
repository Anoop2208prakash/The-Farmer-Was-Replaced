<img width="1180" height="610" alt="gemini-svg" src="https://github.com/user-attachments/assets/02198442-57ad-47b8-bfca-11121429df1c" />
<svg width="1180" height="610" viewBox="0 0 1180 610" xmlns="http://www.w3.org/2000/svg" style="background-color: #030712;">
  <defs>
    <radialGradient id="bgGlow1" cx="20%" cy="30%" r="50%">
      <stop offset="0%" stop-color="#7C3AED" stop-opacity="0.15">
        <animate attributeName="stop-opacity" values="0.15; 0.25; 0.15" dur="8s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#030712" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="bgGlow2" cx="80%" cy="80%" r="50%">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.1">
        <animate attributeName="stop-opacity" values="0.1; 0.2; 0.1" dur="10s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#030712" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7C3AED">
        <animate attributeName="stop-color" values="#7C3AED; #22D3EE; #10B981; #7C3AED" dur="10s" repeatCount="indefinite" />
      </stop>
      <stop offset="50%" stop-color="#22D3EE">
        <animate attributeName="stop-color" values="#22D3EE; #10B981; #7C3AED; #22D3EE" dur="10s" repeatCount="indefinite" />
      </stop>
      <stop offset="100%" stop-color="#10B981">
        <animate attributeName="stop-color" values="#10B981; #7C3AED; #22D3EE; #10B981" dur="10s" repeatCount="indefinite" />
      </stop>
    </linearGradient>

    <linearGradient id="asciiGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#22D3EE" />
      <stop offset="100%" stop-color="#7C3AED" />
      <animate attributeName="y1" values="0%; 100%; 0%" dur="15s" repeatCount="indefinite" />
      <animate attributeName="y2" values="100%; 200%; 100%" dur="15s" repeatCount="indefinite" />
    </linearGradient>

    <linearGradient id="borderShimmer" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="rgba(255,255,255,0.08)" />
      <stop offset="50%" stop-color="rgba(255,255,255,0.3)">
        <animate attributeName="offset" values="0; 1; 0" dur="5s" repeatCount="indefinite" />
      </stop>
      <stop offset="100%" stop-color="rgba(255,255,255,0.08)" />
    </linearGradient>

    <filter id="glass" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="8" stdDeviation="16" flood-color="#000000" flood-opacity="0.4" />
    </filter>
    
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="8" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>

    <filter id="noise">
      <feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="3" stitchTiles="stitch"/>
      <feColorMatrix type="matrix" values="1 0 0 0 0, 0 1 0 0 0, 0 0 1 0 0, 0 0 0 0.03 0" />
    </filter>

    <clipPath id="panelClip"><rect width="1180" height="610" rx="0"/></clipPath>
    <clipPath id="leftPanelClip"><rect x="40" y="40" width="418" height="530" rx="24"/></clipPath>
    <clipPath id="rightPanelClip"><rect x="490" y="40" width="650" height="530" rx="24"/></clipPath>
    
    <clipPath id="typingClip1">
      <rect x="0" y="-30" width="0" height="40">
        <animate attributeName="width" values="0; 320; 320; 0; 0" keyTimes="0; 0.2; 0.45; 0.5; 1" dur="10s" repeatCount="indefinite" />
      </rect>
    </clipPath>
    <clipPath id="typingClip2">
      <rect x="0" y="-30" width="0" height="40">
        <animate attributeName="width" values="0; 0; 0; 320; 320; 0" keyTimes="0; 0.45; 0.5; 0.7; 0.95; 1" dur="10s" repeatCount="indefinite" />
      </rect>
    </clipPath>

    <clipPath id="asciiReveal">
      <rect x="0" y="0" width="418" height="0">
        <animate attributeName="height" values="0; 530" dur="2.5s" fill="freeze" />
      </rect>
    </clipPath>
  </defs>

  <rect width="1180" height="610" fill="#030712" />
  
  <g opacity="0.8">
    <circle cx="300" cy="150" r="400" fill="url(#bgGlow1)">
      <animateTransform attributeName="transform" type="translate" values="0 0; 50 20; -20 -30; 0 0" dur="15s" repeatCount="indefinite" />
    </circle>
    <circle cx="900" cy="450" r="450" fill="url(#bgGlow2)">
      <animateTransform attributeName="transform" type="translate" values="0 0; -40 -50; 30 20; 0 0" dur="18s" repeatCount="indefinite" />
    </circle>
  </g>

  <rect width="1180" height="610" style="pointer-events:none;" filter="url(#noise)" />

  <g fill="#22D3EE" opacity="0.3">
    <circle cx="150" cy="100" r="1.5"><animate attributeName="cy" values="100; 50; 100" dur="4s" repeatCount="indefinite"/><animate attributeName="opacity" values="0; 0.6; 0" dur="4s" repeatCount="indefinite"/></circle>
    <circle cx="400" cy="500" r="2"><animate attributeName="cy" values="500; 400; 500" dur="7s" repeatCount="indefinite"/><animate attributeName="opacity" values="0; 0.5; 0" dur="7s" repeatCount="indefinite"/></circle>
    <circle cx="800" cy="200" r="1"><animate attributeName="cy" values="200; 250; 200" dur="5s" repeatCount="indefinite"/><animate attributeName="opacity" values="0; 0.8; 0" dur="5s" repeatCount="indefinite"/></circle>
    <circle cx="1050" cy="450" r="2"><animate attributeName="cy" values="450; 380; 450" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0; 0.4; 0" dur="6s" repeatCount="indefinite"/></circle>
  </g>

  <g filter="url(#glass)">
    <rect x="40" y="40" width="418" height="530" rx="24" fill="#0F172A" fill-opacity="0.6" stroke="url(#borderShimmer)" stroke-width="1.5" />
    <g clip-path="url(#leftPanelClip)">
      <g clip-path="url(#asciiReveal)">
        <g>
          <animateTransform attributeName="transform" type="translate" values="0,0; 0,-8; 0,0" dur="6s" repeatCount="indefinite"/>
          <text x="249" y="80" text-anchor="middle" font-family="'Courier New', Courier, monospace" font-size="11.5" font-weight="bold" fill="url(#asciiGrad)" letter-spacing="1.5" xml:space="preserve" filter="url(#glow)">
            .::::::.
         .dMMMMMMMMMMb.
       .dMMMMMMMMMMMMMMb.
      dMMMMMMMMMMMMMMMMMMb
     dMMMMMMMMMMMMMMMMMMMMb
     MMMMMMMMMMMMMMMMMMMMMM
     MMMM' _        _ `MMMM
     MMM' (O)      (O) `MMM
     MMM.      /\      .MMM
     MMMM.   =----=   .MMMM
     MMMMMM.........MMMMMMM
      MMMMMMMMMMMMMMMMMMMM
       MMMMMMMMMMMMMMMMMM
         `TMMMMMMMMMMT'
   ..._._.MMMM_MM_MMMM._._...
 .dMMMMMMMMMMMMMMMMMMMMMMMMMMb.
dMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMb
MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM
MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM
MMMMMMMMMM|   |MM|   |MMMMMMMMMM
MMMMMMMMMM|   |MM|   |MMMMMMMMMM
MMMMMMMMMM|   |MM|   |MMMMMMMMMM
MMMMMMMMMM|___|MM|___|MMMMMMMMMM
MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM
MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM
          </text>
        </g>
      </g>
      <rect x="40" y="40" width="418" height="3" fill="#22D3EE" opacity="0.15" filter="url(#glow)">
        <animate attributeName="y" values="40; 570; 40" dur="4s" repeatCount="indefinite" />
      </rect>
    </g>
  </g>

  <g filter="url(#glass)">
    <rect x="490" y="40" width="650" height="530" rx="24" fill="#0F172A" fill-opacity="0.6" stroke="url(#borderShimmer)" stroke-width="1.5" />
    
    <g transform="translate(514, 60)">
      <circle cx="10" cy="0" r="6" fill="#EF4444" opacity="0.8"/>
      <circle cx="30" cy="0" r="6" fill="#F59E0B" opacity="0.8"/>
      <circle cx="50" cy="0" r="6" fill="#10B981" opacity="0.8"/>
    </g>

    <g transform="translate(530, 110)">
      
      <g opacity="0">
        <animate attributeName="opacity" values="0;1" begin="0.2s" dur="0.8s" fill="freeze" />
        <text x="0" y="0" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="32" font-weight="800" fill="#F8FAFC">
          Hi 👋 I'm Anoop Prakash
        </text>
      </g>

      <g transform="translate(0, 45)">
        <g clip-path="url(#typingClip1)">
          <text x="0" y="0" font-family="'Courier New', Courier, monospace" font-size="22" font-weight="600" fill="url(#accentGrad)">
            Full Stack Developer
          </text>
        </g>
        <g clip-path="url(#typingClip2)">
          <text x="0" y="0" font-family="'Courier New', Courier, monospace" font-size="22" font-weight="600" fill="url(#accentGrad)">
            High-Performance Web Apps
          </text>
        </g>
        <rect x="0" y="-18" width="12" height="24" fill="#22D3EE" filter="url(#glow)">
          <animate attributeName="x" values="0; 270; 270; 0; 0; 340; 340; 0" keyTimes="0; 0.2; 0.45; 0.5; 0.5; 0.7; 0.95; 1" dur="10s" repeatCount="indefinite" />
          <animate attributeName="opacity" values="1; 0; 1" dur="0.8s" repeatCount="indefinite" />
        </rect>
      </g>

      <g transform="translate(0, 100)" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="15" fill="#94A3B8">
        
        <g opacity="0"><animate attributeName="opacity" values="0;1" begin="1.2s" dur="0.5s" fill="freeze" />
          <text x="0" y="0" font-weight="600">Location:</text>
          <text x="110" y="0" fill="#F8FAFC">Jaipur, Rajasthan, India</text>
        </g>
        
        <g opacity="0"><animate attributeName="opacity" values="0;1" begin="1.5s" dur="0.5s" fill="freeze" />
          <text x="0" y="30" font-weight="600">Education:</text>
          <text x="110" y="30" fill="#F8FAFC">BCA, Sagar Institute of Research and Technology</text>
        </g>
        
        <g opacity="0"><animate attributeName="opacity" values="0;1" begin="1.8s" dur="0.5s" fill="freeze" />
          <text x="0" y="60" font-weight="600">Focus:</text>
          <text x="110" y="60" fill="#F8FAFC">Scalable Architectures &amp; Mobile-Responsive UI</text>
        </g>

        <g opacity="0"><animate attributeName="opacity" values="0;1" begin="2.1s" dur="0.5s" fill="freeze" />
          <text x="0" y="90" font-weight="600">Portfolio:</text>
          <text x="110" y="90" fill="#22D3EE">anoop-industry.dev</text>
        </g>
      </g>

      <g transform="translate(0, 250)">
        <g opacity="0">
          <animate attributeName="opacity" values="0;1" begin="2.5s" dur="0.5s" fill="freeze" />
          <text x="0" y="0" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="700" letter-spacing="1.5" fill="#475569">TECH STACK</text>
        </g>

        <g transform="translate(0, 20)">
          <g opacity="0"><animate attributeName="opacity" values="0;1" begin="2.7s" dur="0.5s" fill="freeze" />
            
            <g transform="translate(0, 0)">
              <rect width="85" height="34" rx="17" fill="rgba(34,211,238,0.05)" stroke="rgba(34,211,238,0.3)" stroke-width="1.2">
                <animate attributeName="stroke" values="rgba(34,211,238,0.3); rgba(34,211,238,0.8); rgba(34,211,238,0.3)" dur="3s" begin="0s" repeatCount="indefinite"/>
              </rect>
              <text x="42.5" y="22" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13" font-weight="500" fill="#F8FAFC">React</text>
            </g>

            <g transform="translate(95, 0)">
              <rect width="115" height="34" rx="17" fill="rgba(124,58,237,0.05)" stroke="rgba(124,58,237,0.3)" stroke-width="1.2">
                <animate attributeName="stroke" values="rgba(124,58,237,0.3); rgba(124,58,237,0.8); rgba(124,58,237,0.3)" dur="3s" begin="0.5s" repeatCount="indefinite"/>
              </rect>
              <text x="57.5" y="22" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13" font-weight="500" fill="#F8FAFC">TypeScript</text>
            </g>

            <g transform="translate(220, 0)">
              <rect width="105" height="34" rx="17" fill="rgba(16,185,129,0.05)" stroke="rgba(16,185,129,0.3)" stroke-width="1.2">
                <animate attributeName="stroke" values="rgba(16,185,129,0.3); rgba(16,185,129,0.8); rgba(16,185,129,0.3)" dur="3s" begin="1s" repeatCount="indefinite"/>
              </rect>
              <text x="52.5" y="22" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13" font-weight="500" fill="#F8FAFC">MongoDB</text>
            </g>

            <g transform="translate(335, 0)">
              <rect width="90" height="34" rx="17" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.2)" stroke-width="1.2">
                <animate attributeName="stroke" values="rgba(255,255,255,0.2); rgba(255,255,255,0.6); rgba(255,255,255,0.2)" dur="3s" begin="1.5s" repeatCount="indefinite"/>
              </rect>
              <text x="45" y="22" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13" font-weight="500" fill="#F8FAFC">Vercel</text>
            </g>
          </g>

          <g opacity="0"><animate attributeName="opacity" values="0;1" begin="3.0s" dur="0.5s" fill="freeze" />
            
            <g transform="translate(0, 45)">
              <rect width="90" height="34" rx="17" fill="rgba(244,63,94,0.05)" stroke="rgba(244,63,94,0.3)" stroke-width="1.2">
                <animate attributeName="stroke" values="rgba(244,63,94,0.3); rgba(244,63,94,0.8); rgba(244,63,94,0.3)" dur="3s" begin="0.2s" repeatCount="indefinite"/>
              </rect>
              <text x="45" y="22" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13" font-weight="500" fill="#F8FAFC">Prisma</text>
            </g>

            <g transform="translate(100, 45)">
              <rect width="80" height="34" rx="17" fill="rgba(168,85,247,0.05)" stroke="rgba(168,85,247,0.3)" stroke-width="1.2">
                 <animate attributeName="stroke" values="rgba(168,85,247,0.3); rgba(168,85,247,0.8); rgba(168,85,247,0.3)" dur="3s" begin="0.7s" repeatCount="indefinite"/>
              </rect>
              <text x="40" y="22" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13" font-weight="500" fill="#F8FAFC">Vite</text>
            </g>

            <g transform="translate(190, 45)">
              <rect width="80" height="34" rx="17" fill="rgba(236,72,153,0.05)" stroke="rgba(236,72,153,0.3)" stroke-width="1.2">
                 <animate attributeName="stroke" values="rgba(236,72,153,0.3); rgba(236,72,153,0.8); rgba(236,72,153,0.3)" dur="3s" begin="1.2s" repeatCount="indefinite"/>
              </rect>
              <text x="40" y="22" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13" font-weight="500" fill="#F8FAFC">SCSS</text>
            </g>

            <g transform="translate(280, 45)">
              <rect width="70" height="34" rx="17" fill="rgba(249,115,22,0.05)" stroke="rgba(249,115,22,0.3)" stroke-width="1.2">
                 <animate attributeName="stroke" values="rgba(249,115,22,0.3); rgba(249,115,22,0.8); rgba(249,115,22,0.3)" dur="3s" begin="1.7s" repeatCount="indefinite"/>
              </rect>
              <text x="35" y="22" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13" font-weight="500" fill="#F8FAFC">Git</text>
            </g>
          </g>
        </g>
      </g>

      <g transform="translate(0, 375)" opacity="0">
        <animate attributeName="opacity" values="0;1" begin="3.5s" dur="0.8s" fill="freeze" />
        
        <g transform="translate(0,0)" fill="#94A3B8">
          <circle cx="16" cy="16" r="20" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.1)"/>
          <path d="M16 4C9.37 4 4 9.37 4 16c0 5.3 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C8.422 21.77 7.55 21.45 7.55 21.45c-1.16-.793.088-.776.088-.776 1.282.09 1.956 1.316 1.956 1.316 1.138 1.95 2.985 1.387 3.712 1.06.115-.824.445-1.387.81-1.705-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.457.396.865 1.179.865 2.376 0 1.714-.015 3.096-.015 3.515 0 .322.215.698.825.576C24.565 25.795 28 21.3 28 16c0-6.63-5.37-12-12-12z" />
          <animate attributeName="fill" values="#94A3B8; #F8FAFC; #94A3B8" dur="4s" begin="0s" repeatCount="indefinite" />
        </g>

        <g transform="translate(60,0)" fill="#94A3B8">
          <circle cx="16" cy="16" r="20" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.1)"/>
          <path d="M9.3 25H4.8V12.1h4.5V25zM7 10.3c-1.5 0-2.6-1.2-2.6-2.6S5.5 5 7 5s2.6 1.2 2.6 2.6-1.1 2.7-2.6 2.7zM26.2 25h-4.5v-6.2c0-1.5 0-3.4-2.1-3.4-2.1 0-2.4 1.6-2.4 3.3V25h-4.5V12.1h4.3v1.8h.1c.6-1.1 2-2.3 4.2-2.3 4.5 0 5.3 3 5.3 6.8V25z" />
          <animate attributeName="fill" values="#94A3B8; #22D3EE; #94A3B8" dur="4s" begin="1s" repeatCount="indefinite" />
        </g>

        <g transform="translate(120,0)" fill="#94A3B8">
          <circle cx="16" cy="16" r="20" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.1)"/>
          <path d="M19.4 6h3.4L15.4 14.5 24 26h-6.7l-5.3-6.9-6 6.9H2.6l7.8-8.9L2 6h6.9l4.8 6.3L19.4 6zM18.3 24h1.9L8 7.9H5.9L18.3 24z" />
          <animate attributeName="fill" values="#94A3B8; #F8FAFC; #94A3B8" dur="4s" begin="2s" repeatCount="indefinite" />
        </g>
      </g>
    </g>
  </g>
</svg>
