
import React, {useEffect, useState} from 'react'
import { useParams } from 'react-router-dom'
import API from '../api/axios'
export default function CourseDetail(){
  const {id}=useParams(); const [course,setCourse]=useState(null)
  useEffect(()=>{ if(id) API.get('/'+id+'/?format=json').then(r=>setCourse(r.data)).catch(e=>console.error(e)) },[id])
  if(!course) return <div>Loading...</div>
  return (<div>
    <h1 className='text-2xl font-bold'>{course.title}</h1>
    <p className='mt-2'>{course.description}</p>
    <div className='mt-6 grid gap-4'>{(course.lessons||[]).map(l=> (<div key={l.id} className='card'><h4>{l.title}</h4><p className='text-sm'>{l.transcript}</p></div>))}</div>
  </div>)
}
