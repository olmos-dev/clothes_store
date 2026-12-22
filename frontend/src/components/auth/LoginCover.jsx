
import cover from '../../assets/shopping-bag-rafiki.svg'


export default function LoginCover() {
  return (
    <div className="hidden lg:block relative bg-gray-200">
      {/* Aquí pondrás la imagen de fondo */}
      <img
        src={cover}
        alt=""
        className="absolute inset-0 h-full w-full object-cover"
      />
    </div>
  )
}
