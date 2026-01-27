"""
Starting Template

Once you have learned how to use classes, you can begin your program with this
template.

If Python and Arcade are installed, this example can be run from the command line with:
python -m arcade.examples.starting_template
"""
import arcade
import random 

SPRITE_SCALING_PLAYER = 2
SPRITE_SCALING_FOOD = 2
FOOD_COUNT = 150

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
WINDOW_TITLE = "Bug Game"


class GameView(arcade.View):
    # Main application class.

    def __init__(self):
        # parent class initilizer 
        super().__init__()

        # variables for the sprite lists
        self.player_list = None
        self.food_list = None
        self.om_nom = arcade.load_sound("./carrotnom-92106.mp3")

        # variable to hold the player sprite
        self.player_sprite = None

        #score and text display 
        self.score = 0
        self.score_display = None

        # hiding the mouse 
        self.window.set_mouse_visible(False)

        self.background_color = arcade.color.AMETHYST

    def setup(self):
        # set up the game and initialize the variables 

        self.player_list = arcade.SpriteList()
        self.food_list = arcade.SpriteList()

        # reset the score and score display 
        self.score = 0
        self.score_display = arcade.Text(
            text="Score: 0", x=10, y=20,
            color = arcade.color.WHITE, font_size=14)
        
        # player set up 
        img = "./stoplight_bug.png"
        self.player_sprite = arcade.Sprite(img, scale = SPRITE_SCALING_PLAYER)
        self.player_sprite.position = 50, 50
        self.player_list.append(self.player_sprite)

        # create the food 
        for i in range(FOOD_COUNT):
            food = arcade.Sprite("./watermelon.png", scale=SPRITE_SCALING_FOOD)

            food.center_x = random.randrange(WINDOW_WIDTH)
            food.center_y = random.randrange(WINDOW_HEIGHT)

            self.food_list.append(food)


    def on_draw(self):
        """
        Render the screen.
        """

        # This command should happen before we start drawing. It will clear
        # the screen to the background color, and erase what we drew last frame.
        self.clear()

        self.food_list.draw()
        self.player_list.draw()
        self.score_display.draw()

    def on_mouse_motion(self, x, y, delta_x, delta_y):
        """
        Called whenever the mouse moves.
        """
        self.player_sprite.position = x,y

    def on_update(self, delta_time):
        """
        All the logic to move, and the game logic goes here.
        Normally, you'll call update() on the sprite lists that
        need it.
        """
        food_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.food_list)

        old_score = self.score

        # loop through each colliding sprite, remove it, and add it to the score
        for food in food_hit_list:
            food.remove_from_sprite_lists()
            self.score += 1
            arcade.play_sound(self.om_nom, volume=.5)

        # update the score display 
        if old_score != self.score:
            self.score_display.text = f"Score: {self.score}"

        


def main():
    """ Main function """
    # Create a window class. This is what actually shows up on screen
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)

    # Create and setup the GameView
    game = GameView()
    game.setup()

    # Show GameView on screen
    window.show_view(game)

    # Start the arcade game loop
    arcade.run()



if __name__ == "__main__":
    main()