import { PuffLoader } from 'react-spinners';

export default function LoaderContent({ size = 100, color = '#2563EB', fullScreen = true }) {
  const container = fullScreen
    ? 'fixed inset-0 z-50 flex items-center justify-center bg-slate-100/80 backdrop-blur-sm'
    : 'w-full min-h-[300px] flex items-center justify-center';

  return (
    <div className={container}>
      <PuffLoader color={color} size={size} />
    </div>
  );
}