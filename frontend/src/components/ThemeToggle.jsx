
import React, {useEffect, useState} from 'react'
export default function ThemeToggle(){
  const [theme, setTheme] = useState(localStorage.theme || (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'))
  useEffect(()=>{ document.documentElement.classList.toggle('dark', theme==='dark'); localStorage.theme = theme },[theme])
  return (<button onClick={()=>setTheme(theme==='dark'?'light':'dark')} className='p-2 rounded-lg card'>
    {theme==='dark' ? '🌙 Dark' : '☀️ Light'}
  </button>)
}
