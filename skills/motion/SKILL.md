---
name: motion
description: "Production-grade animation, gesture, and transition development using Motion (v14+, formerly Framer Motion) across React (motion/react), Vanilla JS (motion), and modern frameworks. Use when creating UI animations, exit transitions with AnimatePresence, spring physics, scroll-linked effects, gestures, shared layout morphs, or optimizing animation performance."
---

# Motion (formerly Framer Motion) Development & Animation Standard

This skill governs the design, implementation, and optimization of 120fps GPU-accelerated animations using **Motion** (v14+).

---

## 1. Package & Import Standards

Motion v12+ unified under the `motion` package. Always use the canonical package:

```bash
npm install motion
# or
pnpm add motion
# or
yarn add motion
```

### Modern Import Paths
- **React (React 18 / 19, Next.js App Router, Vite):**
  ```tsx
  import * as motion from "motion/react-client" // For Next.js Client Components
  // or
  import { motion, AnimatePresence } from "motion/react"
  ```
  *(Avoid legacy `import { motion } from "framer-motion"` in new code).*

- **Vanilla JavaScript / TypeScript:**
  ```ts
  import { animate, scroll, inView, timeline, stagger } from "motion"
  ```

- **Mini / Bundle-Sensitive:**
  ```ts
  import { animate } from "motion/mini"
  ```

---

## 2. Core React Patterns

### Basic Animation & Transitions
```tsx
import { motion } from "motion/react"

export function FadeInCard({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{
        duration: 0.4,
        ease: [0.16, 1, 0.3, 1], // Custom cubic bezier
      }}
      className="p-6 bg-slate-900 rounded-xl border border-slate-800"
    >
      {children}
    </motion.div>
  )
}
```

### Spring Physics (Natural & Organic Motion)
Prefer springs over duration curves for UI interactions (buttons, modals, dialogs):
```tsx
<motion.button
  whileHover={{ scale: 1.03 }}
  whileTap={{ scale: 0.97 }}
  transition={{
    type: "spring",
    stiffness: 400,
    damping: 25,
  }}
  className="px-4 py-2 bg-blue-600 text-white rounded-lg"
>
  Click Me
</motion.button>
```

### Staggered Children with Variants
```tsx
const containerVariants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.08,
      delayChildren: 0.1,
    },
  },
}

const itemVariants = {
  hidden: { opacity: 0, y: 12 },
  visible: {
    opacity: 1,
    y: 0,
    transition: { type: "spring", stiffness: 350, damping: 25 },
  },
}

export function StaggerList({ items }: { items: string[] }) {
  return (
    <motion.ul
      variants={containerVariants}
      initial="hidden"
      animate="visible"
      className="space-y-2"
    >
      {items.map((item) => (
        <motion.li key={item} variants={itemVariants} className="p-3 bg-slate-800 rounded">
          {item}
        </motion.li>
      ))}
    </motion.ul>
  )
}
```

---

## 3. Exit Animations with `AnimatePresence`

`AnimatePresence` allows components to animate out when removed from the React component tree:
```tsx
import { motion, AnimatePresence } from "motion/react"

export function Toast({ message, isVisible }: { message: string; isVisible: boolean }) {
  return (
    <AnimatePresence mode="wait">
      {isVisible && (
        <motion.div
          key="toast"
          initial={{ opacity: 0, y: -20, scale: 0.95 }}
          animate={{ opacity: 1, y: 0, scale: 1 }}
          exit={{ opacity: 0, y: -15, scale: 0.95 }}
          transition={{ duration: 0.2 }}
          className="fixed top-4 right-4 bg-emerald-600 text-white px-4 py-2 rounded-lg shadow-lg"
        >
          {message}
        </motion.div>
      )}
    </AnimatePresence>
  )
}
```
> [!IMPORTANT]
> Immediate children of `AnimatePresence` MUST have a unique `key` prop so Motion can track which node is entering or leaving.

---

## 4. Layout Animations (`layout` and `layoutId`)

Smoothly animate layout changes (size, position, flex reordering, shared tabs) without calculating manual dimensions:

### Animated Tabs Pill
```tsx
import { useState } from "react"
import { motion } from "motion/react"

const tabs = ["Overview", "Features", "Pricing"]

export function TabBar() {
  const [activeTab, setActiveTab] = useState(tabs[0])

  return (
    <div className="flex gap-2 p-1 bg-slate-900 rounded-lg border border-slate-800">
      {tabs.map((tab) => (
        <button
          key={tab}
          onClick={() => setActiveTab(tab)}
          className="relative px-4 py-2 text-sm font-medium text-slate-200 transition-colors"
        >
          {activeTab === tab && (
            <motion.div
              layoutId="active-pill"
              className="absolute inset-0 bg-blue-600 rounded-md"
              transition={{ type: "spring", stiffness: 500, damping: 35 }}
            />
          )}
          <span className="relative z-10">{tab}</span>
        </button>
      ))}
    </div>
  )
}
```

---

## 5. Scroll & In-View Animations

### Scroll-Linked Progress Bar
```tsx
import { motion, useScroll, useSpring } from "motion/react"

export function ScrollProgress() {
  const { scrollYProgress } = useScroll()
  const scaleX = useSpring(scrollYProgress, { stiffness: 100, damping: 30 })

  return (
    <motion.div
      style={{ scaleX }}
      className="fixed top-0 left-0 right-0 h-1 bg-blue-500 origin-left z-50"
    />
  )
}
```

### Viewport Trigger (`whileInView`)
```tsx
<motion.div
  initial={{ opacity: 0, y: 30 }}
  whileInView={{ opacity: 1, y: 0 }}
  viewport={{ once: true, margin: "-50px" }}
  transition={{ duration: 0.5 }}
>
  Content reveals when scrolled into view
</motion.div>
```

---

## 6. Vanilla JS / High-Performance Dom Animations

When React overhead is unnecessary or outside a React component:

```ts
import { animate, scroll, inView, timeline } from "motion"

// Simple animation
animate(".box", { x: 100, opacity: 1 }, { duration: 0.8, ease: "easeOut" })

// Timeline sequence
timeline([
  [".hero-title", { opacity: [0, 1], y: [20, 0] }, { duration: 0.5 }],
  [".hero-subtitle", { opacity: [0, 1], y: [10, 0] }, { duration: 0.4, at: "-0.2" }],
  [".hero-cta", { scale: [0.8, 1], opacity: [0, 1] }, { duration: 0.3 }]
])

// Native Scroll Linked (WAAPI hardware accelerated)
scroll(animate(".progress", { scaleX: [0, 1] }), {
  target: document.querySelector(".article")
})
```

---

## 7. Performance Best Practices

1. **Hardware-Accelerated Properties Only:**
   - Always animate `transform` (`x`, `y`, `scale`, `rotate`) and `opacity`.
   - Never animate layout properties directly (`width`, `height`, `top`, `left`, `margin`, `padding`) unless using `layout` prop.
2. **Reduced Motion Accessibility:**
   Always respect user accessibility preferences:
   ```tsx
   import { useReducedMotion } from "motion/react"

   const shouldReduceMotion = useReducedMotion()
   const animate = shouldReduceMotion ? { opacity: 1 } : { opacity: 1, y: 0 }
   ```
3. **Avoid Unnecessary Re-renders:**
   - Define variants outside component render cycles.
   - Use `useMotionValue` and `useTransform` for values driven by mouse, touch, or scroll to bypass React re-renders.
