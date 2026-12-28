import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Box } from './box';

describe('Box', () => {
  let component: Box;
  let fixture: ComponentFixture<Box>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Box],
    }).compileComponents();

    fixture = TestBed.createComponent(Box);
    component = fixture.componentInstance;
    fixture.componentRef.setInput('title', 'My title');
    fixture.componentRef.setInput('text', 'Some text');
    fixture.componentRef.setInput('author', 'Jane Doe');
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });

  it('should render title, text and author', () => {
    const element = fixture.nativeElement as HTMLElement;
    const paragraphs = element.querySelectorAll('p');

    expect(element.querySelector('h2')?.textContent).toBe('My title');
    expect(paragraphs[0].textContent).toBe('Some text');
    expect(paragraphs[1].textContent).toBe('Jane Doe');
  });
});
