"""Global constants for DriveSmart. Tweak values here, not in the modules."""
WIDTH, HEIGHT, FPS = 1024, 720, 60
PLAY_W = 800                      # driving viewport width
PANEL_W = WIDTH - PLAY_W          # dashboard panel width

# --- Road geometry (pixels). Indian traffic keeps LEFT: lanes 0-1 go "up", 2-3 oncoming.
LANE_W, NUM_LANES = 100, 4
ROAD_LEFT = 200
ROAD_RIGHT = ROAD_LEFT + LANE_W * NUM_LANES
ROAD_MID = ROAD_LEFT + LANE_W * NUM_LANES // 2
BARRIER_L, BARRIER_R = 150, 650   # guard rails (collision limits)
CAR_SCREEN_Y = 540                # player's fixed screen row (world scrolls past)

# --- Driving model (speeds in km/h, shown to the player; 1 km/h = PX_PER_KMH px/s)
PX_PER_KMH = 6
MAX_SPEED, MAX_REVERSE = 120.0, 15.0
ACCEL, COAST, BRAKE, REV_ACCEL = 14.0, 4.0, 40.0, 5.0   # km/h per second
MAX_HEADING = 18.0                # max visual/steering angle in degrees

# --- Indicators: 0.34 s on / 0.34 s off ~= 88 flashes per minute (real cars: 60-120)
BLINK_HALF_PERIOD = 0.34

# --- Colours
C_WHITE, C_AMBER, C_RED, C_GREEN = (240, 240, 240), (255, 176, 0), (230, 50, 50), (70, 200, 100)
C_ASPHALT, C_GRASS, C_DIRT = (58, 58, 62), (62, 122, 52), (146, 126, 96)
C_PANEL, C_DIM = (20, 23, 31), (70, 74, 84)
