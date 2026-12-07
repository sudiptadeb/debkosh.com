<template>
  <svg
    class="dmark"
    :width="size"
    :height="size"
    viewBox="0 0 100 100"
    aria-hidden="true"
  ><rect class="dmark-tile" width="100" height="100" rx="22" /><g transform="translate(50,50) scale(0.0404,-0.0404) translate(-912,-393)"><path transform="translate(0,0)" d="M270 -14Q211 -14 159.5 15.5Q108 45 77.0 102.0Q46 159 46 240V256Q46 337 77.0 394.0Q108 451 159.0 480.5Q210 510 270 510Q315 510 345.5 499.5Q376 489 395.0 473.0Q414 457 424 439H442V700H568V0H444V60H426Q409 32 373.5 9.0Q338 -14 270 -14ZM308 96Q366 96 405.0 133.5Q444 171 444 243V253Q444 325 405.5 362.5Q367 400 308 400Q250 400 211.0 362.5Q172 325 172 253V243Q172 171 211.0 133.5Q250 96 308 96Z" fill="currentColor"/><path transform="translate(624,0)" d="M296 -14Q222 -14 165.5 17.5Q109 49 77.5 106.5Q46 164 46 242V254Q46 332 77.0 389.5Q108 447 164.0 478.5Q220 510 294 510Q367 510 421.0 477.5Q475 445 505.0 387.5Q535 330 535 254V211H174Q176 160 212.0 128.0Q248 96 300 96Q353 96 378.0 119.0Q403 142 416 170L519 116Q505 90 478.5 59.5Q452 29 408.0 7.5Q364 -14 296 -14ZM175 305H407Q403 348 372.5 374.0Q342 400 293 400Q242 400 212.0 374.0Q182 348 175 305Z" fill="currentColor"/><path transform="translate(1187,0)" d="M368 -14Q301 -14 265.0 9.0Q229 32 212 60H194V0H70V700H196V439H214Q225 457 243.5 473.0Q262 489 292.5 499.5Q323 510 368 510Q428 510 479.0 480.5Q530 451 561.0 394.0Q592 337 592 256V240Q592 159 561.0 102.0Q530 45 479.0 15.5Q428 -14 368 -14ZM330 96Q388 96 427.0 133.5Q466 171 466 243V253Q466 325 427.5 362.5Q389 400 330 400Q272 400 233.0 362.5Q194 325 194 253V243Q194 171 233.0 133.5Q272 96 330 96Z" fill="currentColor"/><path d="M46,698 L1779,698 L1779,801 L46,801Z" fill="currentColor"/></g></svg>
</template>

<script setup lang="ts">
// The deb mark: "deb" under the kosh lid, the root of the project icon family.
// Drawn from ~/PW_TOOLS/project-icons (Space Grotesk 700 outlines); the tile
// follows --ink and the letters --bg, so it inverts with the theme.
withDefaults(defineProps<{ size?: number }>(), { size: 24 })
</script>

<style scoped>
.dmark {
  flex-shrink: 0;
  color: var(--bg);
}

.dmark-tile {
  fill: var(--ink);
}
</style>
