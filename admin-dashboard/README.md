# Clarity Life Admin Dashboard

A read-only admin dashboard for viewing Supabase database tables.

## Tech Stack

- **React 18** - UI library
- **Vite 5** - Build tool
- **TypeScript** - Type safety
- **Shadcn UI** - Component library
- **TailwindCSS** - Styling
- **Supabase** - Database

## Features

- 📊 View all database tables
- 🔍 Search and filter table data
- 📱 Responsive design
- 🎨 Beautiful UI with Shadcn components
- 👀 Read-only mode (no editing)

## Setup

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Configure environment variables:**
   ```bash
   cp .env.example .env.local
   ```

   Edit `.env.local` and add your Supabase credentials:
   ```
   VITE_SUPABASE_URL=https://your-project.supabase.co
   VITE_SUPABASE_ANON_KEY=your-anon-key
   ```

3. **Run development server:**
   ```bash
   npm run dev
   ```

4. **Open browser:**
   Navigate to http://localhost:5173

## Available Tables

- ⚙️ Configuration
- 🎯 Goals
- 📁 Projects
- ✅ Tasks
- 🔄 Habits
- ✓ Habit Completions
- 📊 Effort Tracking
- 🏷️ Tags
- 🔗 Task Tags
- 🔗 Project Tags
- 🚩 Task Milestones
- 📝 Task Notes

## Security

⚠️ **Important:** This dashboard uses the Supabase anonymous key and is intended for **local development only**. Do not deploy to production without proper authentication.

## Building for Production

```bash
npm run build
npm run preview
```

## License

Private - Part of Clarity Life project
