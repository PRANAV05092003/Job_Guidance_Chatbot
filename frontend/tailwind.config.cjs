/**** Tailwind Config ****/
/**** cjs format for widest compatibility ****/
module.exports = {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#6366f1',
          dark: '#4f46e5'
        },
        accent: '#06b6d4'
      }
    }
  },
  plugins: []
}
