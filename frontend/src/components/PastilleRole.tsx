import { Icon } from "./Icon";

/** Le rôle d'un membre de l'équipe, en vert, à côté de son pseudo ou de son niveau. */
export function PastilleRole() {
  return (
    <span className="pastille-role">
      <Icon name="shield" size={14} />
      Modérateur
    </span>
  );
}
