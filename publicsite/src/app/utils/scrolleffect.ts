import { ElementRef } from "@angular/core";

export function isScrolled(visible: boolean, element: ElementRef): boolean {
    if (visible) return true;
    const rect = element?.nativeElement.getBoundingClientRect();
    return rect?.top <= window.innerHeight * 0.75;
}