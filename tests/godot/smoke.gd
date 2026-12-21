extends SceneTree

func _initialize() -> void:
	var monitor = load("res://performance_monitor.gd")
	if monitor == null:
		quit(1)
		return
	var node = monitor.new()
	root.add_child.call_deferred(node)
	await process_frame
	await process_frame
	node._process(2.0)
	print("Performance monitor smoke test passed")
	quit(0)
