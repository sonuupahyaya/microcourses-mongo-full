
import React from 'react'
import { Link } from 'react-router-dom'
export default function CourseCard({course}){
  return (<div className='card'>
    <h3 className='text-xl font-semibold'>{course.title}</h3>
    <p className='mt-2 text-sm'>{course.description}</p>
    <div className='mt-4 flex justify-between items-center'>
      <Link to={'/courses/'+course.id} className='px-4 py-2 bg-blue-600 text-white rounded-lg'>View</Link>
      <span className='text-xs text-gray-500'>{course.lessons?.length || 0} lessons</span>
    </div>
  </div>)
}
