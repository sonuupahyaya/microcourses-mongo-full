
import React, {useEffect, useState} from 'react'
import API from '../api/axios'
import CourseCard from '../components/CourseCard'

export default function Courses(){
  const [courses,setCourses]=useState([])
  useEffect(()=>{ API.get('/').then(r=>setCourses(r.data)).catch(e=>console.error(e)) },[])
  return (<div>
    <h1 className='text-3xl mb-4'>Courses</h1>
    <div className='grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6'>
      {courses.map(c=> <CourseCard key={c.id} course={c}/>)}
    </div>
  </div>)
}
