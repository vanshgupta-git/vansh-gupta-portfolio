import { ArrowRight } from "lucide-react";

const Card = ({
  title,
  description,
  projectLink,
  projectImage,
  className = "",
}: {
  title: string;
  description: string;
  projectLink: string;
  projectImage: string;
  className?: string;
}) => {
  return (
    <div className={`flex flex-col sm:flex-row justify-between gap-5 p-5 sm:p-6 border border-gray-200 rounded-2xl shadow-lg bg-amber-50 ${className}`}>
      <div className="flex flex-col justify-between gap-3">
        <div>
          <h3 className="text-base sm:text-lg font-bold text-gray-900">{title}</h3>
          <p className="text-sm text-gray-700 mt-1">{description}</p>
        </div>

        <a
          href={projectLink}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-1.5 font-medium text-sm text-gray-900 hover:text-black transition w-fit"
        >
          <span>View</span>
          <ArrowRight size={16} />
        </a>
      </div>

      <img
        className="w-full sm:w-44 md:w-52 h-40 sm:h-36 md:h-44 object-contain rounded-xl shadow-md shrink-0"
        src={projectImage}
        alt={title}
      />
    </div>
  );
};

export default Card;
