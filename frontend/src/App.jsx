
import React, {useEffect, useState} from 'react'
import { Routes, Route, Link } from 'react-router-dom'
import Courses from './pages/Courses'
import CourseDetail from './pages/CourseDetail'
import CreatorApply from './pages/CreatorApply'
import Progress from './pages/Progress'
import ThemeToggle from './components/ThemeToggle'

export default function App(){
  return (<div className='min-h-screen'>
    <nav className='flex items-center justify-between p-4 bg-white dark:bg-slate-800 shadow'>
      <Link to='/' className='font-bold'>MicroCourses</Link>
      <div className='flex items-center gap-4'>
        <Link to='/creator/apply'>Creator Apply</Link>
        <Link to='/progress'>Progress</Link>
        <ThemeToggle/>
      </div>
    </nav>
    <main className='p-6'>
      <Routes>
        <Route path='/' element={<Courses/>} />
        <Route path='/courses/:id' element={<CourseDetail/>} />
        <Route path='/creator/apply' element={<CreatorApply/>} />
        <Route path='/progress' element={<Progress/>} />
      </Routes>
    </main>
  </div>)
}
