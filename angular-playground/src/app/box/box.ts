import { Component, input } from '@angular/core';

@Component({
  imports: [],
  selector: 'app-box',
  styleUrl: './box.scss',
  templateUrl: './box.html',
})
export class Box {
  readonly title = input.required<string>();
  readonly text = input.required<string>();
  readonly author = input.required<string>();
}
