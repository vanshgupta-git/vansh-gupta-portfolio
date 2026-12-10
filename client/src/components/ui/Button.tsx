import { ArrowRight } from "lucide-react";

interface ButtonProps {
  title: React.ReactNode;
  className?: string;
  href?: string;
  onClick?: () => void;
}

const Button = ({
  title,
  className = "",
  href,
  onClick,
}: ButtonProps) => {
  if (href) {
    return (
      <a
        className={`inline-flex items-center justify-between gap-2 rounded-full border border-black cursor-pointer whitespace-nowrap ${className}`}
        href={href}
        onClick={onClick}
      >
        <span>{title}</span>
        <ArrowRight className="w-4 h-4 sm:w-[18px] sm:h-[18px] shrink-0" />
      </a>
    );
  }

  return (
    <button
      type="button"
      className={`inline-flex items-center justify-between gap-2 rounded-full border border-black cursor-pointer whitespace-nowrap ${className}`}
      onClick={onClick}
    >
      <span>{title}</span>
      <ArrowRight className="w-4 h-4 sm:w-[18px] sm:h-[18px] shrink-0" />
    </button>
  );
};

export default Button;
