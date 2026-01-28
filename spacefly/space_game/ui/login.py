# ui/login.py
"""Game Main Menu"""
import pygame
import os
import json


class MainMenu:
    def __init__(self, screen):
        """
        Initialize game main menu
        
        Args:
            screen: pygame screen
        """
        self.screen = screen
        self.width, self.height = screen.get_size()
        self.font = pygame.font.SysFont('Arial', 36)
        self.small_font = pygame.font.SysFont('Arial', 24)
        self.text_color = (255, 255, 255)
        self.background_color = (0, 0, 0)
        self.button_color = (50, 50, 100)
        self.button_hover_color = (100, 100, 150)
        self.highlight_color = (255, 215, 0)
        
        # Buttons
        self.buttons = {
            'start': pygame.Rect(self.width // 2 - 150, self.height // 2 - 100, 300, 50),
            'load': pygame.Rect(self.width // 2 - 150, self.height // 2 - 30, 300, 50),
            'save': pygame.Rect(self.width // 2 - 150, self.height // 2 + 40, 300, 50),
            'settings': pygame.Rect(self.width // 2 - 150, self.height // 2 + 110, 300, 50),
            'quit': pygame.Rect(self.width // 2 - 150, self.height // 2 + 180, 300, 50)
        }
        
        # Title
        self.title = self.font.render("Space Game", True, self.text_color)
        self.subtitle = self.small_font.render("Relativistic Space Explorer", True, self.text_color)
        
        # Save directory
        self.save_dir = "saves"
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir)
        
        # Menu state
        self.current_menu = 'main'  # main, load, save, settings
        self.save_slots = self._load_save_slots()
    
    def _load_save_slots(self):
        """
        Load save slot information
        
        Returns:
            List of save slots
        """
        save_slots = []
        for i in range(1, 6):  # 5 save slots
            save_file = os.path.join(self.save_dir, f"save{i}.json")
            if os.path.exists(save_file):
                try:
                    with open(save_file, 'r') as f:
                        save_data = json.load(f)
                    save_slots.append({
                        'slot': i,
                        'name': save_data.get('name', f'Save {i}'),
                        'date': save_data.get('date', ''),
                        'exists': True
                    })
                except:
                    save_slots.append({
                        'slot': i,
                        'name': f'Save {i} (Corrupted)',
                        'date': '',
                        'exists': True
                    })
            else:
                save_slots.append({
                    'slot': i,
                    'name': f'Empty Slot {i}',
                    'date': '',
                    'exists': False
                })
        return save_slots
    
    def handle_event(self, event):
        """
        Handle events
        
        Args:
            event: pygame event
        
        Returns:
            Operation result
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            
            if self.current_menu == 'main':
                # Main menu buttons
                for button_name, rect in self.buttons.items():
                    if rect.collidepoint(mouse_pos):
                        if button_name == 'start':
                            return 'start_game'
                        elif button_name == 'load':
                            self.current_menu = 'load'
                            return None
                        elif button_name == 'save':
                            self.current_menu = 'save'
                            return None
                        elif button_name == 'settings':
                            self.current_menu = 'settings'
                            return None
                        elif button_name == 'quit':
                            return 'quit'
            
            elif self.current_menu in ['load', 'save', 'settings']:
                # Back button
                back_rect = pygame.Rect(50, 50, 150, 40)
                if back_rect.collidepoint(mouse_pos):
                    self.current_menu = 'main'
                    return None
                
                # Save slots
                if self.current_menu in ['load', 'save']:
                    for i, slot in enumerate(self.save_slots):
                        slot_rect = pygame.Rect(self.width // 2 - 200, 150 + i * 70, 400, 50)
                        if slot_rect.collidepoint(mouse_pos):
                            if self.current_menu == 'load' and slot['exists']:
                                return f'load_save:{slot["slot"]}'
                            elif self.current_menu == 'save':
                                return f'save_game:{slot["slot"]}'
        
        return None
    
    def draw(self):
        """
        Draw main menu
        """
        # Draw background
        self.screen.fill(self.background_color)
        
        # Draw title
        title_rect = self.title.get_rect(center=(self.width // 2, self.height // 2 - 200))
        self.screen.blit(self.title, title_rect)
        
        subtitle_rect = self.subtitle.get_rect(center=(self.width // 2, self.height // 2 - 150))
        self.screen.blit(self.subtitle, subtitle_rect)
        
        if self.current_menu == 'main':
            # Draw main menu buttons
            mouse_pos = pygame.mouse.get_pos()
            for button_name, rect in self.buttons.items():
                if rect.collidepoint(mouse_pos):
                    pygame.draw.rect(self.screen, self.button_hover_color, rect)
                else:
                    pygame.draw.rect(self.screen, self.button_color, rect)
                
                # Button text
                button_texts = {
                    'start': 'Start Game',
                    'load': 'Load Game',
                    'save': 'Save Game',
                    'settings': 'Settings',
                    'quit': 'Quit'
                }
                text = self.small_font.render(button_texts[button_name], True, self.text_color)
                text_rect = text.get_rect(center=rect.center)
                self.screen.blit(text, text_rect)
        
        elif self.current_menu == 'load':
            # Draw load game menu
            self._draw_save_menu('Load Game')
        
        elif self.current_menu == 'save':
            # Draw save game menu
            self._draw_save_menu('Save Game')
        
        elif self.current_menu == 'settings':
            # Draw settings menu
            self._draw_settings_menu()
        
        # Update screen
        pygame.display.flip()
    
    def _draw_save_menu(self, title):
        """
        Draw save menu
        
        Args:
            title: Menu title
        """
        # Draw title
        menu_title = self.font.render(title, True, self.text_color)
        menu_title_rect = menu_title.get_rect(center=(self.width // 2, 100))
        self.screen.blit(menu_title, menu_title_rect)
        
        # Draw back button
        back_rect = pygame.Rect(50, 50, 150, 40)
        mouse_pos = pygame.mouse.get_pos()
        if back_rect.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, self.button_hover_color, back_rect)
        else:
            pygame.draw.rect(self.screen, self.button_color, back_rect)
        back_text = self.small_font.render('Back', True, self.text_color)
        back_text_rect = back_text.get_rect(center=back_rect.center)
        self.screen.blit(back_text, back_text_rect)
        
        # Draw save slots
        for i, slot in enumerate(self.save_slots):
            slot_rect = pygame.Rect(self.width // 2 - 200, 150 + i * 70, 400, 50)
            if slot_rect.collidepoint(mouse_pos):
                pygame.draw.rect(self.screen, self.button_hover_color, slot_rect)
            else:
                pygame.draw.rect(self.screen, self.button_color, slot_rect)
            
            # Save slot info
            slot_text = f"Slot {slot['slot']}: {slot['name']}"
            if not slot['exists']:
                slot_text = f"Slot {slot['slot']}: Empty"
            text = self.small_font.render(slot_text, True, self.text_color)
            text_rect = text.get_rect(center=slot_rect.center)
            self.screen.blit(text, text_rect)
    
    def _draw_settings_menu(self):
        """
        Draw settings menu
        """
        # Draw title
        menu_title = self.font.render('Settings', True, self.text_color)
        menu_title_rect = menu_title.get_rect(center=(self.width // 2, 100))
        self.screen.blit(menu_title, menu_title_rect)
        
        # Draw back button
        back_rect = pygame.Rect(50, 50, 150, 40)
        mouse_pos = pygame.mouse.get_pos()
        if back_rect.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, self.button_hover_color, back_rect)
        else:
            pygame.draw.rect(self.screen, self.button_color, back_rect)
        back_text = self.small_font.render('Back', True, self.text_color)
        back_text_rect = back_text.get_rect(center=back_rect.center)
        self.screen.blit(back_text, back_text_rect)
        
        # Draw settings
        settings = [
            'Resolution: 1280x720',
            'Frame Rate: 60 FPS',
            'Sound: On',
            'Music: On',
            'Controls: Default'
        ]
        
        for i, setting in enumerate(settings):
            setting_rect = pygame.Rect(self.width // 2 - 200, 150 + i * 70, 400, 50)
            pygame.draw.rect(self.screen, self.button_color, setting_rect)
            text = self.small_font.render(setting, True, self.text_color)
            text_rect = text.get_rect(center=setting_rect.center)
            self.screen.blit(text, text_rect)
