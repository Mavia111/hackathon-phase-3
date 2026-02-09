@echo off
setlocal

cd /d "C:\Users\DELL\Documents\Hackathon2\phase3\frontend"

REM Activate Node.js environment (assuming Node is installed globally)
REM If using nvm or similar, you might need to uncomment and adjust the following line:
REM call nvm use latest

REM Start the Next.js development server
npm run dev

endlocal