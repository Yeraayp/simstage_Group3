define laser ranger(
	sensor(
		range [0.0 5.6]
		fov 240.0
		samples 240
	)

	color "blue"
	size [0.06 0.06 0.06]
)

define Group3_robot position(
	odom_error [0.03 0.03 0.00 0.05]
	localization "odom"
	size [0.8 0.7 0.2]
	gui_nose 1
	drive "diff"
	color "red"
	block(
		points 5
		point[0] [2 0]
		point[1] [0 2]
		point[2] [-2 2]
		point[3] [-2 -2]
		point[4] [0 -2]
		z [0 1]
	)
	block(
		points 3
		point[0] [0 0]
		point[1] [-2 2]
		point[2] [-2 -2]
		z [1.5 1]
	)
	block(
		points 4
		point[0] [0 0.50]
		point[1] [0 1.50]
		point[2] [-0.50 1.50]
		point[3] [-0.50 0.50]
		z [1.25 1]
	)
	block(
		points 4
		point[0] [0 -0.50]
		point[1] [0 -1.50]
		point[2] [-0.50 -1.50]
		point[3] [-0.50 -0.50]
		z [1.25 1]
	)
		
	laser(pose [0.23 0.0 -0.15 0.0])
)