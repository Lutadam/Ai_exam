import { FC, JSX } from "react";
import { BackNavigationBar } from "./back-navigation-bar";

interface HeaderNavigationProps {
    additionalButtons?: React.ReactNode;
    hasBackButton?: boolean;
    backLink?: string;
    additionalText?: string;
}

export const HeaderNavigation: FC<HeaderNavigationProps> = ({ additionalButtons, hasBackButton, backLink,additionalText }) => {
    return (
      <header className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center h-16">
            {hasBackButton && backLink && (
                <BackNavigationBar link={backLink} />
            )}
            {additionalButtons}
            {additionalText}
          </div>
        </div>
      </header>
    );
}