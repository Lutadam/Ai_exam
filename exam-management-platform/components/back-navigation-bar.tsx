import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { ArrowLeft } from 'lucide-react';
import { FC } from 'react';

interface BackNavigationBarProps {
    link: string;
}

export const BackNavigationBar: FC<BackNavigationBarProps> = ({ link }) => {
  return (
    <div className="flex items-center gap-3">
      <Link href={link}>
        <Button variant="ghost" size="sm">
          <ArrowLeft className="w-4 h-4" />
        </Button>
      </Link>
    </div>
  );
};
