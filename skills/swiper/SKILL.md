---
name: swiper
description: Production-grade integration, configuration, and troubleshooting for Swiper touch slider (v14+) across Vanilla JS, React, Vue, and Vite projects.
---

# Swiper Touch Slider Agent Skill

This skill guides the autonomous architecture, implementation, responsive customization, and troubleshooting of modern touch sliders using **Swiper (v14+)**.

---

## 1. When to Use & When NOT to Use

### ✅ When to Use:
- Building mobile-first or desktop touch carousels, hero sliders, galleries, or testimonial swipers.
- Configuring advanced 3D transitions: Coverflow, Cube, Flip, Fade, or Creative effects.
- Setting up synchronized thumbnail carousels, responsive multi-slide grids, or infinite loop sliders.
- Implementing accessible slider controls (ARIA announcements, keyboard navigation, focusable bullets).
- Resolving slider bugs (e.g., JSDOM testing errors, layout shifts, resize recalculations, loop indexing).

### ❌ When NOT to Use:
- Native single-page CSS snap scrolling without touch/swipe mechanics or programmatic pagination.
- Pure back-end data pipelines with no browser DOM presentation.

---

## 2. Core Installation & Modular CSS Matrix

### Package Installation
```bash
npm install swiper@^14.3.0
```

### CSS Import Rules (Vite / Modern Bundlers)
In Swiper v14+, styles can be imported either as a complete bundle or as targeted modular stylesheets:

```javascript
// Option A: Full Bundle (Recommended for rapid development)
import 'swiper/css/bundle';

// Option B: Lean Modular CSS (Optimized for bundle size)
import 'swiper/css';
import 'swiper/css/navigation';
import 'swiper/css/pagination';
import 'swiper/css/effect-coverflow';
import 'swiper/css/effect-fade';
```

> [!WARNING]
> In Swiper v14, `swiper/css/autoplay` is an empty file. Do NOT import `swiper/css/autoplay` as some strict CSS minifiers (e.g. LightningCSS) will flag empty imported files.

---

## 3. Implementation Archetypes

### Archetype A: Modern Vanilla JS / Vite (Hardware-Accelerated Coverflow)

```javascript
import Swiper from 'swiper';
import { Navigation, Pagination, Autoplay, Keyboard, A11y, EffectCoverflow } from 'swiper/modules';
import 'swiper/css/bundle';

export function createCoverflowSlider(selector = '.swiper', options = {}) {
  const container = typeof selector === 'string' ? document.querySelector(selector) : selector;
  if (!container) {
    console.warn(`[Swiper] Container '${selector}' not found.`);
    return null;
  }

  return new Swiper(container, {
    modules: [Navigation, Pagination, Autoplay, Keyboard, A11y, EffectCoverflow],
    effect: 'coverflow',
    grabCursor: true,
    centeredSlides: true,
    slidesPerView: 'auto',
    loop: true,
    speed: 600,
    coverflowEffect: {
      rotate: 20,
      stretch: 0,
      depth: 150,
      modifier: 1,
      slideShadows: true,
    },
    autoplay: {
      delay: 3500,
      disableOnInteraction: false,
      pauseOnMouseEnter: true,
    },
    pagination: {
      el: '.swiper-pagination',
      clickable: true,
      dynamicBullets: true,
    },
    navigation: {
      nextEl: '.swiper-button-next',
      prevEl: '.swiper-button-prev',
    },
    keyboard: {
      enabled: true,
      onlyInViewport: true,
    },
    breakpoints: {
      320: { slidesPerView: 1, spaceBetween: 16 },
      768: { slidesPerView: 2, spaceBetween: 24 },
      1024: { slidesPerView: 3, spaceBetween: 32 },
    },
    ...options,
  });
}
```

### Archetype B: React / Next.js Component

```tsx
import React from 'react';
import { Swiper, SwiperSlide } from 'swiper/react';
import { Navigation, Pagination, Autoplay, EffectFade } from 'swiper/modules';
import 'swiper/css';
import 'swiper/css/navigation';
import 'swiper/css/pagination';
import 'swiper/css/effect-fade';

interface SlideItem {
  id: string | number;
  title: string;
  image: string;
}

export const HeroSlider: React.FC<{ items: SlideItem[] }> = ({ items }) => {
  return (
    <Swiper
      modules={[Navigation, Pagination, Autoplay, EffectFade]}
      effect="fade"
      loop={true}
      speed={800}
      autoplay={{ delay: 4000, disableOnInteraction: false }}
      pagination={{ clickable: true }}
      navigation={true}
      className="hero-swiper"
    >
      {items.map((item) => (
        <SwiperSlide key={item.id}>
          <div className="slide-card">
            <img src={item.image} alt={item.title} loading="lazy" />
            <h2>{item.title}</h2>
          </div>
        </SwiperSlide>
      ))}
    </Swiper>
  );
};
```

---

## 4. Testing & JSDOM Polyfills (Vitest / Jest)

When running automated tests in JSDOM, Swiper uses `window.matchMedia` for breakpoint calculation. Without a polyfill, tests will throw `TypeError: window.matchMedia is not a function`.

### Standard Vitest Test Setup (`tests/setup.js`)
```javascript
if (typeof window !== 'undefined') {
  Object.defineProperty(window, 'matchMedia', {
    writable: true,
    value: (query) => ({
      matches: false,
      media: query,
      onchange: null,
      addListener: () => {},
      removeListener: () => {},
      addEventListener: () => {},
      removeEventListener: () => {},
      dispatchEvent: () => false,
    }),
  });
}
```

---

## 5. Common Pitfalls & Defense Rules

1. **Dynamic Slide Injection:**
   - When injecting slides dynamically at runtime, always use `swiper.appendSlide(html)` or call `swiper.update()` immediately after modifying child elements in the DOM.
2. **Loop Mode Indexing (`realIndex` vs `activeIndex`):**
   - In `loop: true`, Swiper creates duplicate slides for seamless infinite scrolling.
   - Always read `swiper.realIndex` to get the true semantic slide index (0 to N-1), rather than `swiper.activeIndex` which includes duplicate clones.
3. **Responsive Images & Lazy Loading:**
   - Swiper provides optimized native image support. Ensure images within slides have explicit `width` and `height` CSS attributes to prevent layout reflow during slide swipes.

---

## 6. Continuous Learning & Evolution (`/learn`)

Whenever you discover new UI animations, fix complex touch bugs, or integrate new Swiper modules:
1. Run the `/learn` slash command in Antigravity.
2. Direct the agent to append new archetypes or troubleshooting patterns directly into this `SKILL.md`.
3. Commit the updated file to Git so all team members and devices immediately benefit from the improvement.
