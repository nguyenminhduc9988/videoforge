import os


def resolve_path_within_directory(
    base_dir: str,
    unsafe_path: str,
    *,
    require_file: bool = True,
) -> str:
    # The user-provided path may be a filename, relative path, absolute path,
    # or may include `../` path traversal segments. We resolve it to a real path
    # and use commonpath to check whether it remains within the allowed directory.
    # This is more reliable than a simple string prefix check, covering symlinks,
    # duplicate separators, relative paths, etc. — suitable for upload directories,
    # material directories, and task output directories (whitelist directories).
    if not unsafe_path:
        raise ValueError("empty path is not allowed")

    base_dir_real = os.path.realpath(base_dir)
    candidate_path = unsafe_path
    if not os.path.isabs(candidate_path):
        candidate_path = os.path.join(base_dir_real, candidate_path)

    resolved_path = os.path.realpath(candidate_path)
    try:
        common_path = os.path.commonpath([base_dir_real, resolved_path])
    except ValueError as exc:
        # Different drive letters on Windows trigger ValueError; such paths
        # are definitely outside the allowed directory.
        raise ValueError("path is outside the allowed directory") from exc

    if common_path != base_dir_real:
        raise ValueError("path is outside the allowed directory")

    if require_file and not os.path.isfile(resolved_path):
        raise ValueError("file does not exist")

    return resolved_path
