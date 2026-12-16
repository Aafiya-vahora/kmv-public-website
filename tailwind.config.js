/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./templates/**/*.html', './apps/**/templates/**/*.html'],
  theme: {
    extend: {
      colors: {
        navy: '#1B365D',
        gold: '#C5A059',
      },
    },
  },
  plugins: [],
}