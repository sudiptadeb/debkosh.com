<template>
  <img class="project-icon" :src="`/brand/${name}.svg`" :width="size" :height="size" alt="" />
</template>

<script setup lang="ts">
// A project's icon from public/brand/, exported by ~/PW_TOOLS/project-icons.
withDefaults(defineProps<{ name: string; size?: number }>(), { size: 22 })
</script>

<style scoped>
.project-icon {
  flex-shrink: 0;
  border-radius: 22%;
}

:global([data-theme='dark']) .project-icon {
  box-shadow: 0 0 0 1px var(--border);
}
</style>
