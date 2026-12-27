import type { Metadata } from 'next';
export const metadata: Metadata={title:'AI Resume & Job Matching Platform',description:'AI-assisted resume analysis and job matching'};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body>{children}</body></html>}
