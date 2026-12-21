extends Node
## Godot 4 example: attach to a Node to log performance every second.
@export var interval_seconds: float = 1.0
var elapsed: float = 0.0

func _process(delta: float) -> void:
	elapsed += delta
	if elapsed >= maxf(interval_seconds, 0.1):
		elapsed = 0.0
		print("FPS: %d | Objects: %d | Static memory bytes: %d" % [
			Engine.get_frames_per_second(),
			Performance.get_monitor(Performance.OBJECT_COUNT),
			Performance.get_monitor(Performance.MEMORY_STATIC)
		])
